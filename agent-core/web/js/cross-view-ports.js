/** Expand only the consistency card from its explicitly saved rig; A/B indices stay stable. */
export function crossViewInputs(toolName, config, previous) {
  if (toolName !== 'cross_view_object_consistency') return previous;
  let rig;
  try { rig = JSON.parse(config?.rig_json || '{}'); } catch { return previous; }
  if (!Array.isArray(rig.camera_ids) || ![2, 3].includes(rig.camera_ids.length)) return previous;
  const formats = { rgb: 'image/jpeg', objects: 'data/json', depth: 'image/depth-zlib' };
  return [...'abc'].slice(0, rig.camera_ids.length).flatMap(side =>
    Object.entries(formats).map(([role, format]) => ({
      name: `${side}_${role}`, format, desc: `Camera ${side.toUpperCase()} ${role}`,
      ...(rig.topics?.[side]?.[role] ? { topic: rig.topics[side][role] } : {}),
    })));
}
