import unreal

actors = unreal.EditorLevelLibrary.get_all_level_actors()

for actor in actors:

    if not isinstance(actor, unreal.StaticMeshActor):
        continue

    mesh_comp = actor.get_component_by_class(unreal.StaticMeshComponent)

    if not mesh_comp:
        unreal.log_warning("No mesh component")
    else:
        mesh = mesh_comp.get_editor_property("static_mesh")

        if mesh:
            unreal.log(f"Mesh Name: {mesh.get_name()}")
        else:
            unreal.log_warning("No mesh assigned")

    #Settings (ONLY size here)
    settings = unreal.MaterialProxySettings()
    settings.set_editor_property("texture_size", unreal.IntPoint(1024, 1024))




    # Define what to bake
    material_properties = [
        unreal.MaterialProperty.MP_BASE_COLOR,
        unreal.MaterialProperty.MP_NORMAL,
        unreal.MaterialProperty.MP_ROUGHNESS]

#     # Bake
#     unreal.MaterialBakingLibrary.bake_materials_for_component(
#         mesh_comp,
#         material_properties,
#         settings,
#         "/Game/BakedMaterials"
#     )

#     print(f"Baked: {actor.get_name()}")

# unreal.EditorAssetLibrary.save_loaded_assets()