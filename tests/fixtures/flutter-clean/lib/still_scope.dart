import 'package:flutter/widgets.dart';

// Passes iPhone's reduceMotion on as disableAnimations, so the rest of the app reads one flag.
Widget stillScope(BuildContext context, Widget child) {
  final still = View.of(context).platformDispatcher.accessibilityFeatures.reduceMotion;
  final media = MediaQuery.of(context);
  return MediaQuery(data: media.copyWith(disableAnimations: still || media.disableAnimations), child: child);
}
