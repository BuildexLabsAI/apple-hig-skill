import Foundation

/// Sample content: replace it with the project's own copy, and list what is still a placeholder in the hand-over.
struct Note: Identifiable, Hashable {
    let id: Int
    var title: String
    var text: String
    var saved = false

    static let samples = [
        Note(id: 1, title: "Sample note one", text: "Sample text for the first note.", saved: true),
        Note(id: 2, title: "Sample note two", text: "Sample text for the second note."),
        Note(id: 3, title: "Sample note three", text: "Sample text for the third note."),
    ]
}
