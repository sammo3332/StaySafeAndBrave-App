import Vapor

// A generic storage key for any Content type
private struct BodyStorageKey<T: Content>: StorageKey {
    typealias Value = T
}

// Request extension to get/set typed request body
extension Request {
    /// Stores a decoded body of type `T` into the request
    func setBody<T: Content>(_ body: T) {
        self.storage[BodyStorageKey<T>.self] = body
    }

    /// Retrieves a decoded body of type `T` from the request (if available)
    func getBody<T: Content>(as type: T.Type = T.self) -> T? {
        self.storage[BodyStorageKey<T>.self]
    }
}
