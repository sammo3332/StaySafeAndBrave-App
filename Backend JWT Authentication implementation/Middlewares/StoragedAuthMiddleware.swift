import Vapor
import JWT

/*
Secondary layer of the security middlewares which performs both the base auth check and matching fields within request bodies with user tokens 
by storing contents of request bodies
*/
struct StoragedAuthMiddleware<T: Content & HasUserID>: AsyncMiddleware {
    func respond(to request: Request, chainingTo next: any AsyncResponder) async throws -> Response {
        print("Request auth middleware enabled.")
        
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

        //Decode the request body and check if the user ID both exists and matches with the jwt subject
        let decodedBody = try request.content.decode(T.self)
        request.setBody(decodedBody)

        if decodedBody.userID != jwtUserID{
            throw Abort(.unauthorized, reason: "JWT token does not match userID in request")
        }

        //Look up if the user with this ID actually exists
        guard let user = try await User.find(jwtUserID, on: request.db) else {
            throw Abort(.unauthorized, reason: "User not found")
        }

        //Continue with the related controller
        return try await next.respond(to: request)
    }
}