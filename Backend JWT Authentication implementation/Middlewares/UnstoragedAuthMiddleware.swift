import Vapor
import JWT

/*
Secondary layer of the security middlewares which performs both the base auth check and matching fields within request parameters with user tokens 
without storing contents of request bodies
*/
struct UnstoragedAuthMiddleware: AsyncMiddleware {
    func respond(to request: Request, chainingTo next: any AsyncResponder) async throws -> Response {
        print("Request unstoraged auth middleware enabled.")
        
        //Gather the JWT token
        guard let token = request.headers.first(name: "Authorization")?.replacingOccurrences(of: "Bearer ", with: "") else {
            throw Abort(.unauthorized, reason: "Missing or invalid JWT token")
        }
        
        //Token verification
        let payload = try await request.jwt.verify(token, as: AuthPayload.self)

        //Get token subject/user ID
        guard let jwtUserID = UUID(uuidString: payload.subject.value) else {
            throw Abort(.unauthorized, reason: "Invalid JWT subject")
        }

        //Check the request method
        //If the method is GET, get the user ID from request parameters and check if the user ID matches with the jwt subject
        if ((request.method == .GET)){
            guard let requestedUserID = request.parameters.get("userID", as: UUID.self) else {
                throw Abort(.badRequest, reason: "Missing user ID in URL")
            }
            guard jwtUserID == requestedUserID else {
                throw Abort(.unauthorized, reason: "JWT does not match the user in URL")
            }
        }

        //Look up if the user with this ID actually exists
        guard let user = try await User.find(jwtUserID, on: request.db) else {
            throw Abort(.unauthorized, reason: "User not found")
        }

        //Continue with the related controller
        return try await next.respond(to: request)
    }
}