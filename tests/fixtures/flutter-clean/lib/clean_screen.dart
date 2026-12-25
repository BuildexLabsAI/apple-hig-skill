import 'package:flutter/material.dart';

// Text('x', style: TextStyle(fontSize: 8)) in a comment is not a fault.
class CleanScreen extends StatelessWidget {
  const CleanScreen({super.key, required this.pulse});
  final AnimationController pulse;
  @override
  Widget build(BuildContext context) {
    final features = View.of(context).platformDispatcher.accessibilityFeatures;
    if (!features.reduceMotion && !features.disableAnimations) pulse.repeat();
    return Column(children: [
      Text('Switch( and fontSize: 8 in a string', style: Theme.of(context).textTheme.bodyLarge),
      Padding(padding: const EdgeInsetsDirectional.only(start: 16), child: Container(color: Colors.transparent)),
      IconButton(tooltip: 'Close', onPressed: () {}, icon: const Icon(Icons.close)),
      Semantics(label: 'Share', child: IconButton(onPressed: () {}, icon: const Icon(Icons.share))),
      Switch.adaptive(value: true, onChanged: (_) {}),
    ]);
  }
}
