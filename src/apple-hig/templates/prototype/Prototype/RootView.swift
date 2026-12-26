import SwiftUI

/// The app's top level: a tab bar that can become a sidebar on a wide window.
/// Start the app on one screen for a screenshot: launch argument `-screen notes`.
struct RootView: View {
    enum Place: String { case notes, saved, search }

    @State private var place = Place(rawValue: UserDefaults.standard.string(forKey: "screen") ?? "") ?? .notes
    @State private var notes = Note.samples

    var body: some View {
        TabView(selection: $place) {
            Tab("Notes", systemImage: "note.text", value: .notes) { NotesScreen(notes: $notes) }
            Tab("Saved", systemImage: "bookmark", value: .saved) { SavedScreen(notes: $notes) }
            Tab(value: .search, role: .search) { SearchScreen(notes: $notes) }
        }
        .tabViewStyle(.sidebarAdaptable)
    }
}

#Preview { RootView() }
