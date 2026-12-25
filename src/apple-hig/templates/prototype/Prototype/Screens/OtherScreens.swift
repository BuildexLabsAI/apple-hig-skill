import SwiftUI

struct SavedScreen: View {
    @Binding var notes: [Note]

    private var saved: [Note] { notes.filter(\.saved) }

    var body: some View {
        NavigationStack {
            List(saved) { note in
                NavigationLink(value: note.id) { Label(note.title, systemImage: "bookmark.fill") }
            }
            .overlay {
                if saved.isEmpty {
                    ContentUnavailableView("No Saved Notes", systemImage: "bookmark", description: Text("Save a note to see it here."))
                }
            }
            .navigationTitle("Saved")
            .opensNotes($notes)
        }
    }
}

struct SearchScreen: View {
    @Binding var notes: [Note]
    @State private var query = ""

    private var results: [Note] {
        query.isEmpty ? notes : notes.filter {
            $0.title.localizedCaseInsensitiveContains(query) || $0.text.localizedCaseInsensitiveContains(query)
        }
    }

    var body: some View {
        NavigationStack {
            List(results) { note in
                NavigationLink(note.title, value: note.id)
            }
            .overlay {
                if results.isEmpty, !query.isEmpty { ContentUnavailableView.search(text: query) }
            }
            .navigationTitle("Search")
            // Always visible: by default the field hides above the list until people pull down.
            .searchable(text: $query, placement: .navigationBarDrawer(displayMode: .always), prompt: "Notes")
            .opensNotes($notes)
        }
    }
}

private extension View {
    /// Opens a note by its id, so the open note stays when it leaves the list behind it.
    func opensNotes(_ notes: Binding<[Note]>) -> some View {
        navigationDestination(for: Note.ID.self) { id in
            if let index = notes.wrappedValue.firstIndex(where: { $0.id == id }) {
                NoteDetail(note: notes[index])
            }
        }
    }
}
