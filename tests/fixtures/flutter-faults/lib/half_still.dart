import 'package:flutter/widgets.dart';

// iPhone sets reduceMotion, never disableAnimations, and nothing in this app passes it on: the loop never stops.
void start(BuildContext context, AnimationController spin) {
  if (!MediaQuery.disableAnimationsOf(context)) spin.repeat(); // FAULT motion-ignored
  if (!MediaQuery.disableAnimationsOf(context)) {
    AnimationController(vsync: _vsync)..repeat(); // FAULT motion-ignored
  }
}
