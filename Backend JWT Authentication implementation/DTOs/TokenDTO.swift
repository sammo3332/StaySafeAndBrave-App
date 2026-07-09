import JWT

/**
Data Transfer Object (DTO) for JWT tokens.
Represents a JWT token along with its expiration date.
This structure can be used to send or receive token-related
information between different layers or components.
*/
struct TokenDTO:Content {
    
    /// The JWT token string
    let token: String

    /// The expiration date of the token
    let expiration: Date

    //Initializes a new instance of `TokenDTO`
    init(token: String, context: String, expiration: Date) {
        self.token = token
        self.expiration = expiration
    }
}