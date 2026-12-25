import assert from 'node:assert/strict'
import { access } from 'node:fs/promises'
import { join } from 'node:path'
import { Context } from '@deepseek-ai/cordis'
import { SkillRegistry } from '@deepseek-ai/dsh-skill'
import * as plugin from '../index.mjs'

const expected = ['knowledge-maintenance', 'knowledge-orchestrator', 'project-init']
const ctx = new Context()
const registry = ctx.plugin(SkillRegistry)
const handle = ctx.plugin(plugin)
try {
  await new Promise(resolve => setImmediate(resolve))
  const names = (await ctx.skills.list()).map(s => s.name).sort()
  assert.deepEqual(names, expected)
  for (const name of names) {
    const skill = await ctx.skills.get(name)
    assert.equal(skill.provider, plugin.name)
    assert.ok(skill.content.trim())
    assert.equal(skill.resourceBase.kind, 'directory')
    for (const [, file] of skill.content.matchAll(/\]\((references\/[^)]+)\)/g)) {
      await access(join(skill.resourceBase.path, file))
    }
    if (name === 'knowledge-orchestrator') {
      await access(join(skill.resourceBase.path, 'scripts/check_links.py'))
    }
    console.log('OK', name)
  }
} finally {
  await handle.dispose()
  await registry.dispose()
}
