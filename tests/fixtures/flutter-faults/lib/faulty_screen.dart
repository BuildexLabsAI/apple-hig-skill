import 'package:flutter/material.dart';

// An invented screen. Every line marked FAULT must be found by the audit, on its own line.
class FaultyScreen extends StatelessWidget {
  const FaultyScreen({super.key, required this.spin});
  final AnimationController spin;
  @override
  Widget build(BuildContext context) {
    spin.repeat(); // FAULT motion-ignored
    return MediaQuery(
      data: MediaQuery.of(context).copyWith(textScaler: TextScaler.noScaling), // FAULT fixed-type
      child: Column(children: [
        const Text('Tiny', style: TextStyle(fontSize: 9)), // FAULT text-minimum
        const Text('Thin', style: TextStyle(fontWeight: FontWeight.w200)), // FAULT light-weight
        Container(color: const Color(0xFFEE3366)), // FAULT literal-color
        const Padding(padding: EdgeInsets.only(left: 16)), // FAULT left-right
        IconButton(onPressed: () {}, icon: const Icon(Icons.close)), // FAULT no-label
        IconButton(tooltip: '', onPressed: () {}, icon: const Icon(Icons.close)), // FAULT no-label
        Switch(value: true, onChanged: (_) {}), // FAULT not-native
        Slider(value: 3, onChanged: (_) {}), // FAULT slider-name not-native
        Semantics(label: '', child: Slider.adaptive(value: 3, onChanged: (_) {})), // FAULT slider-name
        CupertinoSlider(value: 3, onChanged: (_) {}), // FAULT slider-name
        const FittedBox(fit: BoxFit.scaleDown, child: Text('A long label')), // FAULT text-shrunk
        TextButton(style: TextButton.styleFrom(tapTargetSize: MaterialTapTargetSize.shrinkWrap), onPressed: () {}, child: const Text('Go')), // FAULT target-shrunk
      ]),
    );
  }
}

void lock() => SystemChrome.setPreferredOrientations([DeviceOrientation.portraitUp]); // FAULT orientation-lock
final app = MaterialApp(themeMode: ThemeMode.light); // FAULT forced-appearance
