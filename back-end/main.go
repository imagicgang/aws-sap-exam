package main

import (
	"context"
	"encoding/json"
	"errors"
	"log"
	"net/http"
	"os"

	"github.com/aws/aws-lambda-go/events"
	"github.com/aws/aws-lambda-go/lambda"
	"github.com/aws/aws-sdk-go-v2/aws"
	"github.com/aws/aws-sdk-go-v2/config"
	"github.com/aws/aws-sdk-go-v2/service/dynamodb"
	"github.com/aws/aws-sdk-go-v2/service/dynamodb/types"
)

type session struct {
	Version   int            `json:"version"`
	Current   int            `json:"current"`
	Responses map[string]any `json:"responses"`
}

type api struct {
	db        *dynamodb.Client
	tableName string
}

func main() {
	if os.Getenv("AWS_LAMBDA_RUNTIME_API") != "" {
		cfg, err := config.LoadDefaultConfig(context.Background())
		if err != nil {
			log.Fatal(err)
		}
		h := &api{db: dynamodb.NewFromConfig(cfg), tableName: os.Getenv("TABLE_NAME")}
		lambda.Start(h.handle)
		return
	}
	addr := ":8080"
	if port := os.Getenv("PORT"); port != "" {
		addr = ":" + port
	}
	http.HandleFunc("GET /health", func(w http.ResponseWriter, _ *http.Request) {
		w.Header().Set("Content-Type", "application/json")
		_, _ = w.Write([]byte(`{"status":"ok"}`))
	})
	log.Printf("API listening on %s (local health mode)", addr)
	log.Fatal(http.ListenAndServe(addr, nil))
}

func (a *api) handle(ctx context.Context, req events.APIGatewayV2HTTPRequest) (events.APIGatewayV2HTTPResponse, error) {
	if req.RequestContext.Authorizer == nil || req.RequestContext.Authorizer.JWT == nil {
		return response(http.StatusUnauthorized, `{"error":"unauthorized"}`), nil
	}
	userID := req.RequestContext.Authorizer.JWT.Claims["sub"]
	if userID == "" {
		return response(http.StatusUnauthorized, `{"error":"unauthorized"}`), nil
	}
	key := map[string]types.AttributeValue{"userId": &types.AttributeValueMemberS{Value: userID}}
	switch req.RequestContext.HTTP.Method {
	case http.MethodGet:
		out, err := a.db.GetItem(ctx, &dynamodb.GetItemInput{TableName: aws.String(a.tableName), Key: key, ConsistentRead: aws.Bool(true)})
		if err != nil {
			return serverError(err)
		}
		if len(out.Item) == 0 {
			return response(http.StatusNoContent, ""), nil
		}
		payload, ok := out.Item["payload"].(*types.AttributeValueMemberS)
		if !ok {
			return serverError(errors.New("invalid session record"))
		}
		return response(http.StatusOK, payload.Value), nil
	case http.MethodPut:
		var value session
		if err := json.Unmarshal([]byte(req.Body), &value); err != nil || value.Version != 1 || value.Current < 1 || value.Current > 529 || value.Responses == nil || len(value.Responses) > 529 {
			return response(http.StatusBadRequest, `{"error":"invalid_session"}`), nil
		}
		payload, err := json.Marshal(value)
		if err != nil {
			return serverError(err)
		}
		_, err = a.db.PutItem(ctx, &dynamodb.PutItemInput{
			TableName: aws.String(a.tableName),
			Item: map[string]types.AttributeValue{
				"userId":  &types.AttributeValueMemberS{Value: userID},
				"payload": &types.AttributeValueMemberS{Value: string(payload)},
			},
		})
		if err != nil {
			return serverError(err)
		}
		return response(http.StatusNoContent, ""), nil
	case http.MethodDelete:
		_, err := a.db.DeleteItem(ctx, &dynamodb.DeleteItemInput{TableName: aws.String(a.tableName), Key: key})
		if err != nil {
			return serverError(err)
		}
		return response(http.StatusNoContent, ""), nil
	default:
		return response(http.StatusMethodNotAllowed, `{"error":"method_not_allowed"}`), nil
	}
}

func response(status int, body string) events.APIGatewayV2HTTPResponse {
	return events.APIGatewayV2HTTPResponse{StatusCode: status, Headers: map[string]string{"content-type": "application/json", "cache-control": "no-store"}, Body: body}
}

func serverError(err error) (events.APIGatewayV2HTTPResponse, error) {
	log.Printf("session api error: %v", err)
	return response(http.StatusInternalServerError, `{"error":"internal_error"}`), nil
}
