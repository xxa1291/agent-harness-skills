import { fileURLToPath } from 'node:url'
import { apply as registerDirectory } from '@deepseek-ai/dsh-skill-filesystem'

export const name = 'agent-harness-skills'
export const inject = ['skills']

export function apply(ctx) {
  // Let DSH own discovery, resource resolution and watcher cleanup.
  registerDirectory(ctx, {
    providerName: name,
    includeDefaultRoots: false,
    bundledSkillDir: fileURLToPath(new URL('./skills/', import.meta.url)),
  })
}
