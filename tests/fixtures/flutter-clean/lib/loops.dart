import 'package:flutter/widgets.dart';

void start(BuildContext context, AnimationController spin) {
  if (!MediaQuery.disableAnimationsOf(context)) spin.repeat();
}
