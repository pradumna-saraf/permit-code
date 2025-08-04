using System;
using System.Text;
using System.Net;
using System.Threading.Tasks;
using System.IO;
using System.Text.Json;
using System.Text.Json.Serialization;
using PermitSDK;
using PermitSDK.Models;
using PermitSDK.OpenAPI.Models;

namespace PermitOnboardingApp
{
    class HttpServer
    {
        public static HttpListener listener;
        public static string url = "http://localhost:8000/";
        public static string clientToken = Environment.GetEnvironmentVariable("PERMIT_API_KEY");
        public static string pdpUrl = Environment.GetEnvironmentVariable("PDP_URL") ?? "http://localhost:7766";
        public static Permit permit = new Permit(
            clientToken,
            "http://localhost:7766",
            "default",
            true
        );
        public static async Task HandleIncomingConnections()
        {
            bool runServer = true;
            while (runServer)
            {
                HttpListenerContext ctx = await listener.GetContextAsync();
                HttpListenerRequest req = ctx.Request;
                HttpListenerResponse resp = ctx.Response;
                string path = req.Url.AbsolutePath.ToLower();
                string method = req.HttpMethod.ToUpper();

                try
                {
                    if (method == "POST" && path == "/register")
                    {
                        await HandleRegister(req, resp);
                    }
                    else if (method == "POST" && path == "/posts")
                    {
                        await HandlePosts(req, resp);
                    }
                    else
                    {
                        resp.StatusCode = 404;
                        await SendJsonAsync(resp, new { error = "Not found" });
                    }
                }
                catch (Exception ex)
                {
                    resp.StatusCode = 500;
                    await SendJsonAsync(resp, new { error = ex.Message });
                }
            }
        }

        public static async Task HandleRegister(HttpListenerRequest req, HttpListenerResponse resp)
        {
            using var reader = new StreamReader(req.InputStream, req.ContentEncoding);
            var body = await reader.ReadToEndAsync();
            var data = JsonSerializer.Deserialize<RegisterRequest>(body);
            if (data == null || string.IsNullOrEmpty(data.email) || string.IsNullOrEmpty(data.first_name) || string.IsNullOrEmpty(data.last_name))
            {
                resp.StatusCode = 400;
                await SendJsonAsync(resp, new { error = "Missing required fields" });
                return;
            }
            var userObj = new UserCreate {
                Key = data.email,
                Email = data.email,
                First_name = data.first_name,
                Last_name = data.last_name,
                Attributes = new System.Collections.Generic.Dictionary<string, object>()
            };
            var user = await permit.Api.SyncUser(userObj);
            var assignedRole = new {
                user = data.email,
                role = "Reader",
                tenant = "default"
            };
            var roleAssignment = await permit.Api.AssignRole(assignedRole.user, assignedRole.role, assignedRole.tenant);
            resp.StatusCode = 201;
            await SendJsonAsync(resp, new { message = "User registered and role assigned", user, role_assignment = roleAssignment });
        }

        public static async Task HandlePosts(HttpListenerRequest req, HttpListenerResponse resp)
        {
            using var reader = new StreamReader(req.InputStream, req.ContentEncoding);
            var body = await reader.ReadToEndAsync();
            var data = JsonSerializer.Deserialize<PostsRequest>(body);
            var action = "create";
            var resource = "Post";
            if (data == null || string.IsNullOrEmpty(data.user))
            {
                resp.StatusCode = 400;
                await SendJsonAsync(resp, new { error = "Missing required fields" });
                return;
            }
            bool permitted = await permit.Check(data.user, action, resource);
            resp.StatusCode = permitted ? 200 : 403;
            await SendJsonAsync(resp, new { message = permitted ? "User is permitted" : "User is not permitted" });
        }

        public static async Task SendJsonAsync(HttpListenerResponse resp, object obj)
        {
            resp.ContentType = "application/json";
            var json = JsonSerializer.Serialize(obj);
            byte[] data = Encoding.UTF8.GetBytes(json);
            await resp.OutputStream.WriteAsync(data, 0, data.Length);
            resp.Close();
        }

        public static void Main(string[] args)
        {
            listener = new HttpListener();
            listener.Prefixes.Add(url);
            listener.Start();
            Console.WriteLine("Listening for connections on {0}", url);
            Task listenTask = HandleIncomingConnections();
            listenTask.GetAwaiter().GetResult();
            listener.Close();
        }

        public class RegisterRequest
        {
            public string email { get; set; }
            public string first_name { get; set; }
            public string last_name { get; set; }
        }
        public class PostsRequest
        {
            public string user { get; set; }
        }
    }
}
