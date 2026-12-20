"""Run in UE 5.7 editor (Python Editor Script Plugin enabled).
Open SilentMaze_Level01 and load all relevant World Partition cells first.
Read-only: does not modify or save assets.
"""
import unreal

actors = unreal.get_editor_subsystem(unreal.EditorActorSubsystem)
for actor in actors.get_all_level_actors():
    label = actor.get_actor_label()
    cls = actor.get_class().get_name()
    origin, extent = actor.get_actor_bounds(False)
    if "door" in (label + cls).lower() or max(extent.x, extent.y) > 1000:
        unreal.log(f"[WHISHPER] {label} | {cls} | scale={actor.get_actor_scale3d()} | center={origin} | half-size={extent}")
        for comp in actor.get_components_by_class(unreal.SkeletalMeshComponent):
            unreal.log(f"  {comp.get_name()} relative scale={comp.get_editor_property('relative_scale3d')}")
unreal.log("[WHISHPER] Inspection complete. No assets changed.")
