
# 3D Architect Explainer PRO
## Documentary Production Pipeline

### 1. Project Initialization
- Load project configuration.
- Read documentary script.
- Load voiceover audio.
- Select video aspect ratio.
- Create output directories.

### 2. Voice Analysis
- Analyze voiceover duration.
- Detect speech and silence regions.
- Extract audio timing information.
- Prepare narration segments.

### 3. Scene Planning
- Divide narration into scenes.
- Assign scene IDs.
- Define start and end timestamps.
- Create scene descriptions.

### 4. Scene Intelligence
- Identify architectural subjects.
- Identify vehicles and machinery.
- Detect construction processes.
- Classify technical diagrams.
- Suggest suitable visual categories.

### 5. Reference Research
- Collect reliable architectural references.
- Record technical dimensions and facts.
- Connect references to relevant scenes.
- Never invent engineering specifications.

### 6. Visual Generation
- Generate scene-specific visual prompts.
- Apply photorealistic rendering requirements.
- Use realistic PBR materials.
- Maintain accurate object proportions.
- Avoid cartoon-like appearance.

### 7. Camera and Animation
- Select cinematic camera movements.
- Define camera angles and focal lengths.
- Plan construction animations.
- Create exploded views and cutaways.
- Maintain physically plausible movement.

### 8. Voice and Visual Synchronization
- Match scenes with narration timestamps.
- Check scene durations.
- Detect timeline gaps and overlaps.
- Use word-level alignment when available.

### 9. Quality Control
- Validate project JSON.
- Validate scene JSON.
- Check missing narration and visual descriptions.
- Check timing and video settings.
- Review generated visuals manually.

### 10. Rendering
- Send approved scene specifications to the rendering system.
- Generate 3D scenes using Blender or a supported renderer.
- Generate AI visuals using configured providers.
- Combine video clips and voiceover.

### 11. Final Export
- Export 9:16 or 16:9 video.
- Verify resolution and frame rate.
- Check audio synchronization.
- Review the final documentary.

## Important Production Rules

1. Photorealism is mandatory.
2. No cartoon vehicles or unrealistic machinery.
3. Visuals must match the narration.
4. Architectural facts must use reliable references.
5. Never fabricate technical dimensions.
6. Maintain visual consistency across scenes.
7. Keep API keys outside source code.
8. Do not approve a scene before quality control.

## Pipeline Status

This document defines the intended workflow.
Individual engines must be integrated and tested before the pipeline can be considered fully automated.
