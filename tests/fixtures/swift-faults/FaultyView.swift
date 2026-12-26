import SwiftUI

// An invented screen. Every line marked FAULT must be found by the audit, on its own line.
struct FaultyView: View {
    @State private var spin = false
    let wide = UIDevice.current.userInterfaceIdiom == .pad // FAULT device-layout
    var body: some View {
        VStack {
            Text("Ten").font(.system(size: 10)) // FAULT text-minimum fixed-type
            Text("Thin").font(.body.weight(.thin)) // FAULT light-weight
            Text("Pink").foregroundStyle(Color(red: 1, green: 0, blue: 0.5)) // FAULT literal-color
            Button { close() } label: { // FAULT no-label target-minimum
                Image(systemName: "xmark").frame(width: 20, height: 20)
            }
            Button { close() } label: { Image(systemName: "xmark") }.accessibilityLabel("") // FAULT no-label
            Button { rate() } label: { Image(systemName: "star"); Text(verbatim: "") } // FAULT no-label
            Button("Next") { next() }.frame(width: 120, height: 36) // FAULT target-default
            Circle().rotationEffect(.degrees(spin ? 360 : 0))
                .animation(.linear.repeatForever(), value: spin) // FAULT motion-ignored
        }
        .toolbarBackground(Color.blue, for: .navigationBar) // FAULT bar-background
        .preferredColorScheme(.dark) // FAULT forced-appearance
    }
}

final class OldLabel: UIView {
    func place(_ label: UILabel) {
        let scaled = UIFont.systemFont(ofSize: 17)
        label.font = UIFontMetrics.default.scaledFont(for: scaled)
        label.font = .systemFont(ofSize: 17) // FAULT fixed-type
    }

    func other(_ label: UILabel) {
        let scaled = UIFont.systemFont(ofSize: 17) // FAULT fixed-type
        label.font = scaled
        label.leftAnchor.constraint(equalTo: leftAnchor).isActive = true // FAULT left-right
    }
}
