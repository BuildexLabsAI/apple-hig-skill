import SwiftUI

/// List and detail: one column in compact width, two side by side in regular width.
struct NotesScreen: View {
    @Binding var notes: [Note]
    @State private var selection: Note.ID?
    @State private var adding = false

    var body: some View {
        NavigationSplitView {
            List(selection: $selection) {
                ForEach(notes) { note in
                    VStack(alignment: .leading) {
                        Text(note.title).font(.headline)
                        if !note.text.isEmpty {
                            Text(note.text).font(.subheadline).foregroundStyle(.secondary)
                        }
                    }
                }
                .onDelete { notes.remove(atOffsets: $0) }
            }
            .overlay {
                if notes.isEmpty {
                    ContentUnavailableView("No Notes", systemImage: "note.text", description: Text("Add a note to see it here."))
                }
            }
            .navigationTitle("Notes")
            .toolbar {
                Button("Add Note", systemImage: "plus") { adding = true }
            }
            // The tab bar has a sidebar button on iPad: a second one next to it would look the same and do another thing.
            .toolbar(removing: .sidebarToggle)
        } detail: {
            if let index = notes.firstIndex(where: { $0.id == selection }) {
                NoteDetail(note: $notes[index])
            } else {
                ContentUnavailableView("Select a Note", systemImage: "note.text")
            }
        }
        .navigationSplitViewStyle(.balanced)
        .sheet(isPresented: $adding) {
            AddNoteSheet { title in
                notes.insert(Note(id: (notes.map(\.id).max() ?? 0) + 1, title: title, text: ""), at: 0)
            }
        }
    }
}

struct NoteDetail: View {
    @Binding var note: Note

    var body: some View {
        ScrollView {
            Text(note.text.isEmpty ? "No text yet." : note.text)
                .frame(maxWidth: .infinity, alignment: .leading)
                .scenePadding()
        }
        .navigationTitle(note.title)
        .navigationBarTitleDisplayMode(.inline)
        .toolbar {
            Button(note.saved ? "Remove from Saved" : "Save", systemImage: note.saved ? "bookmark.fill" : "bookmark") {
                note.saved.toggle()
            }
        }
    }
}

struct AddNoteSheet: View {
    @Environment(\.dismiss) private var dismiss
    @State private var title = ""
    let add: (String) -> Void

    private var ready: Bool { !title.trimmingCharacters(in: .whitespaces).isEmpty }

    var body: some View {
        NavigationStack {
            Form {
                TextField("Title", text: $title)
            }
            .navigationTitle("New Note")
            .navigationBarTitleDisplayMode(.inline)
            .toolbar {
                ToolbarItem(placement: .cancellationAction) {
                    Button("Cancel", systemImage: "xmark", role: .cancel) { dismiss() }
                }
                ToolbarItem(placement: .confirmationAction) {
                    Button("Add", systemImage: "checkmark") {
                        add(title)
                        dismiss()
                    }
                    .disabled(!ready)
                }
            }
        }
        .presentationDetents([.medium, .large])
    }
}
