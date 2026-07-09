import Fluent
import Vapor
import JWT


//Controller responsible for token management
struct AuthController: RouteCollection {

    
    //Registers authentication-related routes to the given RoutesBuilder.
    func boot(routes: any RoutesBuilder) throws {
        let AuthRoutes = routes.grouped("auth")

        // JWT verification endpoint
        AuthRoutes.get(use: self.verify)
    }

    /**
     * This endpoint checks if the JWT token provided in the request is valid.
     * If valid, it prints the payload and returns HTTP status 200 OK. 
     * Throws if JWT verification fails or the token is malformed.
     */
    func verify(req: Request) async throws -> HTTPStatus {
        let payload = try await req.jwt.verify(as: AuthPayload.self)
        print(payload)
        return .ok
    }
}