# Cinematic motion and spatial implementation
Design authored beats with narrative purpose, input, visual anchor, scene state, type state, transition overlap, exit, interruption and static fallback. Motion is not a set of unrelated entry animations.
 
- Scroll: normalize progress to clamp((scrollY-start)/(end-start),0,1), interpolate named chapter keyframes and camera state, reverse deterministically; update dirty frames rather than framework state every tick. Preserve native scroll, deep links, keyboard and reduced motion.
- Camera: position and target splines, local easing and quaternion orientation interpolation where needed. Test framing, clipping and FOV across aspect ratios.
- Materials: physically based parameters, environment reflections, exposure, key/fill/rim lighting and silhouette. Reject near-black-on-near-black visual failures.
- Shaders: isolate a single effect (noise, reveal mask, flow field) using UV/time/input uniforms; bound amplitude, resolution and iteration count. Measure before adoption and preserve a static fallback.
- Kinetic type: reserve text dimensions, prefer line masks and transform/opacity, measure variable-axis reflow. Do not obscure essential copy or delay reading.
- Navigation: coherent menu and route transition language, Escape and focus restoration, native links; no scroll/keyboard trapping.
- Interaction: map intentional drag/touch/pointer to bounded state changes and feedback. Coordinate pointer capture with DOM overlays. Automatic rotation is not visitor-controlled interaction.
 
Demand-render static scenes, invalidate on interaction, suspend offscreen and cap resolution using actual measurements. Test first input, shader compile, texture upload, WebGL context loss/restoration and static fallback. Separate software vs real GPU. Compare baseline and experiment with same motion preference and device. Review actual motion for rhythm, continuity, interruption, original character and storytelling; FPS alone cannot establish sophistication.
