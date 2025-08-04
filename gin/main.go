package main

import (
	"context"
	"log"
	"net/http"
	"os"

	"github.com/gin-gonic/gin"
	"github.com/joho/godotenv"
	"github.com/permitio/permit-golang/pkg/config"
	"github.com/permitio/permit-golang/pkg/enforcement"
	"github.com/permitio/permit-golang/pkg/models"
	"github.com/permitio/permit-golang/pkg/permit"
	"go.uber.org/zap"
)

var permitClient *permit.Client

type UserIn struct {
	Email     string `json:"email" binding:"required,email"`
	FirstName string `json:"first_name" binding:"required"`
	LastName  string `json:"last_name" binding:"required"`
}

type TenantIn struct {
	Key         string  `json:"key" binding:"required"`
	Name        string  `json:"name" binding:"required"`
	Description *string `json:"description"` // Optional
}

type PermissionCheck struct {
	User     string `json:"user" binding:"required"`
	Action   string `json:"action" binding:"required"`
	Resource string `json:"resource" binding:"required"`
}

func main() {
	_ = godotenv.Load()

	apiKey := os.Getenv("PERMIT_API_KEY")
	pdpURL := os.Getenv("http://localhost:7766")

	permitClient = permit.NewPermit(
		config.NewConfigBuilder(apiKey).
			WithLogger(zap.NewExample()).
			WithPdpUrl(pdpURL).
			Build(),
	)

	router := gin.Default()

	router.GET("/", func(c *gin.Context) {
		c.JSON(http.StatusOK, gin.H{"message": "Hello, Gin with Permit!"})
	})

	router.POST("/sync-user", syncUserHandler)
	router.POST("/create-tenant", createTenantHandler)

	// Add a protected route using the middleware
	router.POST("/check-permission", PermissionMiddleware(), func(c *gin.Context) {
		c.JSON(http.StatusOK, gin.H{"message": "You have access to the protected resource!"})
	})

	log.Println("🚀 Server running on http://localhost:8000")
	router.Run(":8000")
}

func syncUserHandler(c *gin.Context) {
	var user UserIn
	if err := c.ShouldBindJSON(&user); err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"error": err.Error()})
		return
	}

	createUser := models.NewUserCreate(user.Email)
	createUser.SetFirstName(user.FirstName)
	createUser.SetLastName(user.LastName)
	createUser.SetEmail(user.Email)

	newUser, err := permitClient.Api.Users.SyncUser(context.Background(), *createUser)
	if err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "Failed to sync user"})
		return
	}
	if newUser == nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "User not found"})
		return
	} else {
		c.JSON(http.StatusOK, newUser)
		return
	}
}

func createTenantHandler(c *gin.Context) {
	var tenant TenantIn
	if err := c.ShouldBindJSON(&tenant); err != nil {
		c.JSON(http.StatusBadRequest, gin.H{"error": err.Error()})
		return
	}
	createTenant := models.NewTenantCreate(tenant.Key, tenant.Name)
	createTenant.Description = tenant.Description
	createTenant.SetName(tenant.Name)

	newTenant, err := permitClient.Api.Tenants.Create(context.Background(), *createTenant)

	if err != nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "Failed to create tenant"})
		return
	}
	if newTenant == nil {
		c.JSON(http.StatusInternalServerError, gin.H{"error": "Tenant not found"})
		return
	} else {
		c.JSON(http.StatusOK, newTenant)
		return
	}
}

// Middleware for permission check
func PermissionMiddleware() gin.HandlerFunc {
	return func(c *gin.Context) {
		user := c.GetHeader("X-User")
		action := c.GetHeader("X-Action")
		resource := c.GetHeader("X-Resource")

		if user == "" || action == "" || resource == "" {
			c.JSON(http.StatusBadRequest, gin.H{"error": "Missing permission headers: X-User, X-Action, X-Resource"})
			c.Abort()
			return
		}

		enfUser := enforcement.UserBuilder(user).Build()
		enfResource := enforcement.ResourceBuilder(resource).Build()

		permitted, err := permitClient.Check(enfUser, enforcement.Action(action), enfResource)
		if err != nil {
			c.JSON(http.StatusInternalServerError, gin.H{"error": "Permission check failed"})
			c.Abort()
			return
		}
		if !permitted {
			c.JSON(http.StatusForbidden, gin.H{"message": "User is not permitted"})
			c.Abort()
			return
		}
		c.Next()
	}
}
