import Vapor
import JWT

//Primary layer of the security middlewares which performs basic token checks and verifications.
struct BaseAuthMiddleware: AsyncMiddleware {
func respond(to request: Request, chainingTo next: any AsyncResponder) async throws -> Response {
        print("Request base auth middleware.")
        
        //Gather the JWT token
        guard let token = request.headers.first(name: "Authorization")?.replacingOccurrences(of: "Bearer ", with: "") else {
            throw Abort(.unauthorized, reason: "Missing or invalid JWT token")
        }
        
        //Token verification
        let payload = try await request.jwt.verify(token, as: AuthPayload.self)

        //Continue with the related controller
        return try await next.respond(to: request)
    }

}