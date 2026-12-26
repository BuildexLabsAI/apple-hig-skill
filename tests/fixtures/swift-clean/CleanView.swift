import SwiftUI

// .font(.system(size: 9)) in a comment is not a fault; "UIScreen.main.bounds" in a string is not either.
struct CleanView: View {
    @Environment(\.horizontalSizeClass) private var width
    @Environment(\.accessibilityReduceMotion) private var reduceMotion
    @State private var pulse = false
    var body: some View {
        VStack(alignment: .leading) {
            Text("UIScreen.main.bounds .preferredColorScheme(.dark)").font(.body).foregroundStyle(.secondary)
            Text(#"A 5" screen .preferredColorScheme(.dark)"#).font(.body)
            Text(#"A \#"# .preferredColorScheme(.dark) quote"#)
            Text(##"""
                A "#quoted"# line .font(.system(size: 9))
                """##)
            Text("Brand").font(.custom("Brand Sans", size: 17, relativeTo: .body))
            Button { close() } label: { Image(systemName: "xmark").frame(width: 44, height: 44) }
                .accessibilityLabel("Close")
            Button("Save", systemImage: "checkmark") { save() }.buttonStyle(.borderedProminent)
            Button(action: share) { Label("Share", systemImage: "square.and.arrow.up") }
            Image(systemName: "heart").frame(width: 12, height: 12)
            Circle().animation(reduceMotion ? nil : .easeInOut.repeatForever(), value: pulse)
        }
        .toolbarBackground(.hidden, for: .navigationBar)
        .environment(\.colorScheme, .light)
    }
}

final class CleanLabel: UIView {
    func place(_ label: UILabel, _ metrics: UIFontMetrics) {
        let base = UIFont.systemFont(ofSize: 17)
        label.font = metrics.scaledFont(for: base)
        label.font = metrics.scaledFont(for: .systemFont(ofSize: 17))
    }
}
