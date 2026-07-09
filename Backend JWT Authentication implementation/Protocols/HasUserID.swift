import Foundation

//The base protocol for the transferable objects which have a non-null userID field
protocol HasUserID {
    var userID: UUID { get }
}