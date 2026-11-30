from kit import *
from reg import add
from template_schema import baked
G = 'Template Builder (Schema-Driven)'
def page(preset, draft=False):
    starts = ''.join(f'<button type="button" class="rounded-full border bg-background px-3 py-1.5 text-sm font-medium hover:bg-mist" data-start="{k}">{l}</button>' for k, l in [('blank', 'Blank'), ('brother-sister', 'Brother–Sister'), ('co-founders', 'Co-Founders')])
    head = page_head('My Templates', 'Template Builder', 'Every field has a sensible default. Change what you need; the preview and check update as you type.',
                     chip('Draft Saved', 'synch', '✓').replace('Draft Saved', '<span id="tb-saved">Draft Saved</span>'), 'layout')
    side = (f'<aside class="space-y-3 lg:sticky lg:top-20 lg:self-start" aria-label="Preview and Check">'
            f'<section class="rounded-lg border bg-card p-4 shadow-sm"><h2 class="text-base font-semibold text-primary">Live Preview</h2><p class="text-xs text-muted-foreground">As it appears in My Templates.</p><div id="tb-preview" class="mt-3"></div></section>'
            f'<section class="rounded-lg border bg-card p-4 shadow-sm"><div class="flex items-center justify-between gap-2"><h2 class="text-base font-semibold text-primary">Best Practice Check</h2><span id="tb-score" class="text-xs font-medium text-muted-foreground"></span></div><ul id="tb-checks" class="mt-3 space-y-2 text-sm"></ul></section>'
            f'<section class="space-y-2 rounded-lg border bg-card p-4 shadow-sm">{btn("Save to My Templates", "../app/templates.html?tab=mine", full=True, icon="check", attrs="data-toast=\'Saved to My Templates\'")}{btn("Create a Relationship From It", "assisted-s1.html", "outline", "arrow", full=True)}'
            f'<div class="grid grid-cols-2 gap-2">{btn("Remember Defaults", None, "ghost", attrs="id=tb-remember")}{btn("Export JSON", None, "ghost", "download", attrs="id=tb-export")}</div>'
            f'<p class="text-xs text-muted-foreground">Remember Defaults saves Mode, Tolerance, Reminders and your label for next time. Export downloads a file that follows <a class="text-deep underline" href="../schema/relationship-template.schema.json">the schema</a>.</p>'
            f'<button type="button" id="tb-reset" class="text-xs font-medium text-deep hover:underline">Start Over</button></section></aside>')
    main = (head + f'<div class="flex flex-wrap items-center gap-2"><span class="text-sm font-medium">Start From:</span>{starts}</div>'
            f'<div class="grid gap-4 lg:grid-cols-[minmax(0,1fr)_22rem]"><div id="tb" class="space-y-4" data-preset="{preset}" {"data-use-draft" if draft else ""}></div>{side}</div>'
            + baked() + '<script src="builder.js"></script>')
    return app_page('Template Builder', main, active='tpl', width='max-w-6xl', crumbs='Templates › Template Builder')
def build():
    add('tb-new', 'Template Builder · Blank (Defaults Pre-Filled)', G, 'v22/template-builder.html', page('blank'), role='initiator', note='Form is rendered from schema/relationship-template.schema.json. Defaults come from tokens and saved preferences.')
    add('tb-edit', 'Template Builder · From Brother–Sister (Library Copy)', G, 'v22/template-builder-edit.html', page('brother-sister'), role='initiator', note='Type-ahead on labels and Aspects, in-context help (?), best-practice check, autosaved draft.')
    add('tb-cofounders', 'Template Builder · From Co-Founders (Work)', G, 'v22/template-builder-cofounders.html', page('co-founders'), role='initiator')
