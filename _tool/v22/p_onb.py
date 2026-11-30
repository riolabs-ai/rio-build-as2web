from kit import *
from reg import add
G = 'Onboarding Path'
STAGES = ['Details', 'Settings', 'Aspects', 'Account', 'Invite', 'Align']

def wiz(stage, title, sub, form, assist, back, nxt, nxt_label='Continue'):
    steps = ''
    for i, s in enumerate(STAGES, 1):
        if i < stage: st, c = '✓', 'bg-synch-tint text-synch border-synch/30'
        elif i == stage: st, c = str(i), 'bg-action text-action-foreground border-action'
        elif i == 6: st, c = '🔒', 'bg-mist text-muted-foreground border-border'
        else: st, c = str(i), 'bg-background text-muted-foreground border-border'
        href = f'assisted-s{i}.html' if i < 6 else None
        lab = f'<span class="flex size-7 items-center justify-center rounded-full border text-xs font-semibold {c}" aria-hidden="true">{st}</span><span class="hidden text-xs font-medium sm:inline {"text-primary" if i == stage else "text-muted-foreground"}">{s}</span>'
        steps += (f'<li class="flex items-center gap-1.5">' + (f'<a href="{href}" class="flex items-center gap-1.5" {"aria-current=step" if i == stage else ""} aria-label="Stage {i} · {s}">{lab}</a>' if href else f'<span class="flex items-center gap-1.5" aria-label="Stage 6 · Align, starts when they accept">{lab}</span>') + (f'<span class="h-px w-3 bg-border sm:w-6" aria-hidden="true"></span>' if i < 6 else '') + '</li>')
    main = (f'<div class="mx-auto max-w-content px-4 py-5 lg:px-6"><ol class="flex flex-wrap items-center gap-1" aria-label="Stages">{steps}</ol>'
      f'<p class="mt-2 text-xs text-muted-foreground">Stage {stage} of 6 · Stages 1–5 Set Up · Stage 6 · Align starts when Elena accepts</p>'
      f'<div class="mt-4 grid grid-cols-1 gap-4 lg:grid-cols-[minmax(0,1fr)_22rem]"><section class="space-y-4 rounded-lg border bg-card p-5 shadow-sm lg:p-6" aria-labelledby="wz-t">'
      f'<div class="space-y-1"><p class="text-xs font-semibold uppercase tracking-wider text-deep">Stage {stage} · {STAGES[stage - 1]}</p><h1 id="wz-t" class="text-2xl font-bold tracking-tight text-primary">{title}</h1><p class="text-base">{sub}</p></div>'
      f'{form}<div class="flex flex-wrap items-center justify-between gap-2 border-t pt-4">{btn("Back", back, "ghost", "back") if back else "<span></span>"}{btn(nxt_label, nxt, icon="arrow")}</div></section>'
      f'<aside class="space-y-3" aria-label="Setup Assistant">{assist}</aside></div></div>')
    top = (f'<header class="sticky top-0 z-30 border-b bg-background/95 backdrop-blur"><div class="mx-auto flex h-14 max-w-content items-center gap-3 px-4 lg:px-6">'
           f'<a href="dashboard.html" class="flex items-center gap-2" aria-label="AlignSynch home">{LOGO.format(a="../app/")}</a><span class="hidden text-sm text-muted-foreground md:inline">· Set Up With the Assistant</span>'
           f'<span class="ml-auto">{chip("Saved", "synch", "✓")}</span>{btn("Save and Exit", "dashboard.html", "outline")}</div></header>')
    return bare_page(f'Stage {stage} · {STAGES[stage - 1]}', top + main, bg='bg-mist')

def tip(title, body, icon='sparkle'):
    return f'<div class="rounded-lg border bg-card p-4 shadow-sm"><p class="flex items-center gap-2 font-semibold text-primary">{ic(icon, "size-4 text-deep")}{title}</p><div class="mt-1.5 space-y-2 text-sm">{body}</div></div>'
def preview_card():
    return (f'<div class="rounded-lg border bg-card p-4 shadow-sm"><p class="text-xs font-semibold uppercase tracking-wider text-deep">Preview · Your Relationship Card</p>'
            f'<div class="mt-2 flex items-start gap-3 rounded-md border p-3"><span class="flex -space-x-2">{avatar("MR", "initiator", "size-8")}{avatar("ER", "counterparty", "size-8")}</span>'
            f'<div class="min-w-0"><p class="font-semibold text-primary" data-bind="name">{t("{{user.display_relationship_name}}")}</p><p class="text-xs text-muted-foreground">{t("{{display.with_line}}")}</p>'
            f'<p class="mt-1">{chip("Draft", "neutral", "✎")}</p></div></div><p class="mt-2 text-xs text-muted-foreground">Change how names show in <a href="../studio/tokens.html" class="text-deep underline">Name Patterns</a>.</p></div>')

def build():
    # ---- onboarding modal over the public template page ----
    patterns = ''.join(f'<button type="button" class="rounded-full border bg-background px-3 py-1 text-xs font-medium hover:bg-mist" data-fill="ob-title" data-value="{E(r(p))}">{t(p)}</button>'
                       for p in ['{{relationship.title}}', '{{initiator.first}} and {{counterparty.first}}', '{{initiator.first}} as {{initiator.label}} and {{counterparty.first}} as {{counterparty.label}}'])
    backdrop = (f'<div class="mx-auto max-w-content px-4 py-8 lg:px-6" aria-hidden="true"><p class="text-xs font-semibold uppercase tracking-wider text-deep">Relationship Template</p><h1 class="mt-1 text-3xl font-bold text-primary">Brother–Sister</h1>'
                f'<p class="mt-2 max-w-xl text-base">For a brother and sister who want to stay close as adults, see where they agree and talk about the rest.</p><div class="mt-4 flex gap-2">{chip("5 Aspects", "neutral", "▦")}{chip("About 3 Minutes", "neutral", "◷")}</div>'
                f'<div class="mt-6 grid gap-3 sm:grid-cols-3">' + ''.join(f'<div class="h-24 rounded-lg border bg-card"></div>' for _ in range(3)) + '</div></div>')
    body = (f'<p>Three quick answers and we’ll fill in the rest. You can change anything before you send.</p>'
            f'<div class="space-y-3">{field("ob-them", "Their First Name", "text", "Elena", "e.g. Elena", attrs="autocomplete=off")}'
            f'<div class="grid gap-3 sm:grid-cols-2">{field("ob-me-l", "You Are Their", "text", "Brother", "Brother", attrs="data-suggest=lexicon.party_labels autocomplete=off")}{field("ob-them-l", "They Are Your", "text", "Sister", "Sister", attrs="data-suggest=lexicon.party_labels autocomplete=off")}</div>'
            f'{field("ob-title", "Relationship Name", "text", r("{{relationship.title}}"), "Name it your way", hint="Or pick a ready-made name:")}<div class="-mt-1 flex flex-wrap gap-1.5">{patterns}</div></div>'
            f'<p class="flex items-start gap-2 rounded-md bg-status p-2.5 text-xs">{ic("lock", "mt-0.5 size-3.5 shrink-0 text-deep")}{t("{{copy.sealed}}")}</p>'
            f'<script>document.addEventListener("click",function(e){{var b=e.target.closest("[data-fill]");if(b){{document.getElementById(b.dataset.fill).value=b.dataset.value;}}}});</script>')
    m = dialog('ob', 'Start With Brother–Sister', body, btn('Set Up Myself', '../app/wizard.html?stage=1', 'ghost') + btn('Continue With the Assistant', 'assisted-s1.html', icon='arrow'), open_=True, size='max-w-lg')
    add('onb-modal', 'Onboarding Modal · Start From a Template', G, 'v22/onboard-modal.html', public_page('Start With Brother–Sister', backdrop + m.replace('data-dialog ', 'data-dialog data-static ')),
        note='Listing → details → this modal. Three fields, the rest is pre-filled from the template and the user’s saved defaults.')

    # ---- assisted wizard ----
    s1 = (f'<div class="flex items-center gap-3 rounded-md border bg-paper p-3">{ic("layout", "size-5 text-deep")}<div class="min-w-0 flex-1"><p class="font-medium text-primary">Brother–Sister</p><p class="text-xs text-muted-foreground">5 Aspects · About 3 Minutes</p></div><a href="../app/relationship-templates.html" class="text-sm font-medium text-deep hover:underline">Change</a></div>'
          f'{field("w-title", "Relationship Name", "text", r("{{relationship.title}}"), "e.g. Staying Close Through Busy Seasons", hint="Only you two see it. 60 characters max.", attrs="maxlength=60 data-live=name")}'
          f'<div class="grid gap-4 sm:grid-cols-2">{field("w-first", "Their First Name", "text", "Elena", "Elena")}{field("w-email", "Their Email", "email", "elena.reyes@example.com", "name@example.com", hint="Used once, for the invite.")}</div>'
          f'<div class="grid gap-4 sm:grid-cols-2">{field("w-mylab", "Your Label", "text", "Brother", "Brother", hint="From your saved default.", attrs="data-suggest=lexicon.party_labels autocomplete=off")}{field("w-theirlab", "Their Label", "text", "Sister", "Sister", attrs="data-suggest=lexicon.party_labels autocomplete=off")}</div>')
    a1 = preview_card() + tip('Why We Ask', '<p>Names and labels make every question read naturally: “How reliably does Elena show up?”</p><p>The email is only used to send one invite and its reminders.</p>', 'help')
    add('onb-assist-s1', 'Assisted Wizard · Stage 1 Details (Pre-Filled)', G, 'v22/assisted-s1.html', wiz(1, 'Who Is This With?', 'We filled this in from the template and your answers. Check it and continue.', s1, a1, None, 'assisted-s2.html'))

    tol = ''.join(f'<label class="flex cursor-pointer items-start gap-3 rounded-md border bg-background p-3 has-[:checked]:border-action has-[:checked]:bg-status"><input type="radio" name="tol" value="{k}" class="mt-0.5 size-4 accent-[hsl(var(--action))]" {"checked" if k == "standard" else ""}><span><span class="font-medium text-primary">{l}{" · Recommended" if k == "standard" else ""}</span><span class="block text-xs text-muted-foreground">{h}</span></span></label>'
                  for k, l, h in [('strict', 'Strict', 'Only the same number counts as In Synch.'), ('standard', 'Standard', 'Within 1 counts as In Synch. Best for a first round.'), ('relaxed', 'Relaxed', 'Within 2 counts as a Small Gap, never a Gap.')])
    s2 = (f'<fieldset class="space-y-2"><legend class="mb-1 text-sm font-medium">Alignment Tolerance</legend>{tol}</fieldset>'
          f'<div class="grid gap-4 sm:grid-cols-2">{select("w-mode", "Mode", [("basic", "Basic Mode · Feel and Wish"), ("advanced", "Advanced Mode · Adds Think and Guess")], "basic")}'
          f'{select("w-rem", "Reminders for Elena", [("off", "Off"), ("gentle", "Gentle · Every 4 Days"), ("standard", "Standard · Every 2 Days")], "standard", "Elena can turn these off.")}</div>'
          f'<label class="flex items-center gap-2 text-sm"><input type="checkbox" class="size-4 accent-[hsl(var(--action))]" checked data-pref="wizard.remember_settings" data-quiet>Remember These Settings for Next Time</label>')
    ex = ''.join(f'<div class="flex items-center justify-between gap-2 py-1.5"><span>You {a} · Elena {b}</span>{chip(w, tn, i)}</div>' for a, b, w, tn, i in [(4, 4, 'In Synch', 'synch', '✓'), (4, 3, 'In Synch', 'synch', '✓'), (5, 3, 'Small Gap', 'small-gap', '◐'), (5, 2, 'Gap', 'gap', '◆')])
    a2 = tip('Preview · Standard Tolerance', f'<div class="divide-y">{ex}</div><p class="text-xs text-muted-foreground">Answers on the 1–5 scale. Colours run apricot to sage.</p>', 'eye') + tip('Good to Know', '<p>You can change these until Elena accepts. After that, either of you can propose a change.</p>', 'help')
    add('onb-assist-s2', 'Assisted Wizard · Stage 2 Settings (Live Preview)', G, 'v22/assisted-s2.html', wiz(2, 'How Should We Compare Answers?', 'The recommended choices are already picked.', s2, a2, 'assisted-s1.html', 'assisted-s3.html'))

    rows = ''
    for i, (ti, q, lo, hi) in enumerate([('Contact Frequency', 'How does how often you are in touch compare to what each wants?', 'Far Short', 'As Wanted'), ('Old Roles', 'How much do old roles still decide how you treat each other?', 'Entirely', 'Not at All'),
                                          ('Showing Up', 'When one of you needs something, how reliably does the other show up?', 'Rarely', 'Always'), ('Parent Decisions', 'How well do you handle decisions about your parents together?', 'Avoided or Fought', 'Shared and Agreed'),
                                          ('Feeling Respected', 'How much does each of you feel respected by the other?', 'Not Much', 'Fully')], 1):
        rows += (f'<li class="rounded-md border bg-background p-3"><div class="flex items-start gap-3"><span class="mt-0.5 font-mono text-xs text-muted-foreground">0{i}</span><div class="min-w-0 flex-1"><p class="flex items-center gap-1.5 font-medium text-primary">{ti}{ic("lock", "size-3.5 text-muted-foreground")}</p>'
                 f'<p class="text-sm">{q}</p><p class="mt-1 text-xs text-muted-foreground">1 · {lo} → 5 · {hi}</p></div><input type="checkbox" role="switch" checked aria-label="Include {ti}" class="mt-1 size-5 accent-[hsl(var(--action))]"></div></li>')
    s3 = (f'<ul class="space-y-2">{rows}</ul><p class="text-xs text-muted-foreground">{ic("lock", "inline size-3")} {t("{{copy.aspect_locked_help}}")} You can still turn an Aspect off.</p>'
          f'<div class="rounded-md border border-dashed p-3">{field("w-add", "Add an Aspect", "text", "", "Type to search, e.g. Money or Time Together", hint="Picking one fills in its question and scale ends.", attrs="data-suggest=lexicon.aspects autocomplete=off")}</div>')
    checks = ''.join(f'<li class="flex items-start gap-2">{chip(w, tn, i)}<span>{x}</span></li>' for w, tn, i, x in [('Pass', 'synch', '✓', '5 Aspects. 4 to 6 works best.'), ('Pass', 'synch', '✓', 'Every question is neutral; no blame words.'), ('Pass', 'synch', '✓', 'Each scale end is a different idea.'), ('Tip', 'status', 'ℹ', 'About 3 minutes for Elena to answer.')])
    a3 = tip('Best Practice Check', f'<ul class="space-y-2">{checks}</ul>', 'checkc') + tip('Preview · What Elena Answers', '<p class="font-medium">Showing Up</p><p>When one of you needs something, how reliably does the other show up?</p><div class="mt-1 grid grid-cols-5 gap-1" aria-hidden="true">' + ''.join(f'<span class="rounded bg-scale-{n} py-1 text-center text-xs font-semibold">{n}</span>' for n in range(1, 6)) + '</div><p class="flex justify-between text-xs text-muted-foreground"><span>Rarely</span><span>Always</span></p>', 'eye')
    add('onb-assist-s3', 'Assisted Wizard · Stage 3 Aspects (Best-Practice Check)', G, 'v22/assisted-s3.html', wiz(3, 'What Will You Each Answer?', 'Five Aspects from the template, all recommended.', s3, a3, 'assisted-s2.html', 'assisted-s4.html'),
        note='Closes the #1426 gap: the Aspect title help line is shown.')

    s4 = (f'<div class="flex items-center gap-3 rounded-md border bg-synch-tint p-3">{avatar("MR")}<div class="min-w-0 flex-1"><p class="font-medium text-primary">Signed In as Marcus Reyes</p><p class="truncate text-xs text-muted-foreground">marcus.reyes@example.com · Email Confirmed</p></div>{chip("Done", "synch", "✓")}</div>'
          f'<p>Your work is saved to your account. Nothing to do here, so continue to the invite.</p><p class="text-sm text-muted-foreground">Not you? <a class="font-medium text-deep underline" href="sign-in.html">Switch Account</a></p>')
    add('onb-assist-s4', 'Assisted Wizard · Stage 4 Account (Already Signed In)', G, 'v22/assisted-s4.html', wiz(4, 'Your Account', 'Already done, because you signed up first.', s4, tip('Why This Stage Exists', '<p>People who start from a template sign up here. You did it earlier, so we skip it for you.</p>', 'help'), 'assisted-s3.html', 'assisted-s5.html'))

    s5 = (f'<div class="space-y-1.5"><label for="w-note" class="text-sm font-medium">Personal Note to Elena</label><textarea id="w-note" rows="3" class="w-full rounded-md border border-input bg-background p-3 text-sm focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-ring" data-t="{E("{{user.invite_note}}")}">{E(r("{{user.invite_note}}"))}</textarea><p class="text-xs text-muted-foreground">Starts from your saved note. Optional.</p></div>'
          f'<div class="grid gap-2 sm:grid-cols-2">{btn("Preview the Email", "../emails/invitation.html", "outline", "mail", attrs="target=_blank")}{btn("Copy Invite Link", None, "outline", "file", attrs="data-copy={{invite.url}}")}</div>'
          + note('Your Free Trial', t('{{copy.trial_starts}} {{copy.then_price}} {{copy.never_charged}}'), 'billing'))
    sees = ''.join(f'<li class="flex items-start gap-2">{ic("eye", "mt-0.5 size-4 shrink-0 text-deep")}{x}</li>' for x in ['Your name, the relationship name and your note', 'The 5 Aspects and the 1–5 scale', 'Your answers, only after you have both answered'])
    never = ''.join(f'<li class="flex items-start gap-2">{ic("eyeoff", "mt-0.5 size-4 shrink-0 text-muted-foreground")}{x}</li>' for x in ['Your other relationships', 'Anything about payment or your plan', 'Your answers before they finish theirs'])
    a5 = tip('What Elena Will See', f'<ul class="space-y-1.5">{sees}</ul>', 'eye') + tip('What Elena Never Sees', f'<ul class="space-y-1.5">{never}</ul>', 'shield')
    add('onb-assist-s5', 'Assisted Wizard · Stage 5 Invite (Preview and Privacy)', G, 'v22/assisted-s5.html', wiz(5, 'Invite Elena', 'Send one invite. Elena joins free.', s5, a5, 'assisted-s4.html', '../app/relationship-detail.html?state=invited&role=initiator', 'Send Invite'),
        note='Primary button names the action ("Send Invite"); the trial line sits under it because the trial starts on accept, not on send.')
