cy.denoising_quality='FAST';cy.use_adaptive_sampling=False;cy.use_light_tree=False
for m in bpy.data.materials:
    m.cycles.emission_sampling='NONE'
    for n in m.node_tree.nodes:
        if n.type=='TEX_NOISE': n.inputs['Detail'].default_value=1.5
