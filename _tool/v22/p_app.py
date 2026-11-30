from kit import *
from reg import add
GD = 'Party Dashboard and Admin'
GN = 'System States and Notifications'

def relrow(ini, who, name_tok, with_line, chips, action, href='../app/relationship-detail.html?state=live&role=initiator'):
    return (f'<li class="flex flex-col gap-3 py-3 sm:flex-row sm:items-center"><div class="flex min-w-0 flex-1 items-start gap-3">{avatar(ini, who)}<div class="min-w-0"><a href="{href}" class="font-semibold text-primary hover:underline">{name_tok}</a>'
            f'<p class="text-xs text-muted-foreground">{with_line}</p><div class="mt-1 flex flex-wrap gap-1.5">{chips}</div></div></div><div class="shrink-0">{action}</div></li>')
def step(title, sub, action, icon='arrow', tone='text-deep'):
    return f'<li class="flex flex-col gap-2 py-3 sm:flex-row sm:items-center"><div class="flex min-w-0 flex-1 gap-3">{ic(icon, "mt-0.5 size-5 shrink-0 " + tone)}<div class="min-w-0"><p class="font-medium text-primary">{title}</p><p class="text-xs text-muted-foreground">{sub}</p></div></div><div class="shrink-0">{action}</div></li>'

def checklist(items):
    done = sum(1 for d, *_ in items if d)
    rows = ''.join(f'<li class="flex items-center gap-3 py-2.5">{chip("Done", "synch", "✓") if d else chip("To Do", "neutral", "○")}<span class="min-w-0 flex-1 {"text-muted-foreground line-through" if d else "font-medium text-primary"}">{l}</span>{"" if d else btn(a, h, "outline")}</li>' for d, l, a, h in items)
    bar = f'<div class="h-2 overflow-hidden rounded-full bg-line" role="progressbar" aria-valuenow="{done}" aria-valuemin="0" aria-valuemax="{len(items)}" aria-label="Getting Started"><span class="block h-full bg-synch-mark" style="width:{int(done / len(items) * 100)}%"></span></div>'
    return card(f'{bar}<p class="text-xs text-muted-foreground">{done} of {len(items)} Done</p><ul class="divide-y">{rows}</ul>', 'Getting Started', 'A few minutes, once. Skip anything you like.')

def build():
    # ---------- initiator dashboard ----------
    head = page_head('Monday, Nov 16', t('{{user.greeting}}'), 'One thing to talk about, and two small jobs.', btn('Create Relationship', 'assisted-s1.html', icon='plus'), 'home')
    steps = ('<ul class="divide-y">' + step('Talk About Parent Decisions', t('{{user.display_relationship_name}}') + ' · widest Gap', btn('Open Align', '../app/align.html', 'outline'), 'chat') +
             step('Add a Card to Resume', 'Back on Track as Co-Founders · Stage 6 is paused', btn('Add a Card', 'billing-trial.html', 'outline'), 'card', 'text-billing-ink') +
             step('Finish and Send the Invite', 'Sharing the Weekend Load · Draft', btn('Continue Setup', 'assisted-s1.html', 'outline'), 'edit') + '</ul>')
    rels = ('<ul class="divide-y">' + relrow('ER', 'counterparty', t('{{user.display_relationship_name}}'), t('{{display.with_line}}'), chip('Live', 'synch', '●') + chip('Free Trial · 3 Days Left', 'billing', '◷'), btn('Open', '../app/relationship-detail.html?state=live&role=initiator', 'outline')) +
            relrow('TR', 'counterparty', 'Planning Dad’s 70th', 'With Tomás · Siblings · Event', chip('Invite Sent', 'status', '✉'), btn('Resend Invite', None, 'outline', attrs="data-toast='Invite Resent'"), '../app/relationship-detail.html?state=invited&role=initiator') +
            relrow('PS', 'counterparty', 'Back on Track as Co-Founders', 'With Priya · Co-Founders', chip('Paused', 'small-gap', '⏸'), btn('Resume', 'billing-trial.html', 'outline'), '../app/relationship-detail.html?state=trial-ended&role=initiator') + '</ul>')
    priv = card(f'<ul class="space-y-2 text-sm">' + ''.join(f'<li class="flex items-start gap-2">{ic(i, "mt-0.5 size-4 shrink-0 text-deep")}<span>{x}</span></li>' for i, x in [
        ('lock', 'Your answers in 3 relationships are sealed until the other person finishes.'), ('eyeoff', 'Nobody outside a relationship can see it exists.'), ('download', 'Last data export: never. <a class="text-deep underline" href="settings-data.html">Download Your Data</a>')]) + '</ul>',
        'Your Privacy', 'At a glance.', btn('Open Privacy Center', 'privacy-center.html', 'outline', 'shield'))
    plan = card(dl([('Plan', 'Basic · ' + t('{{plan.price}}') + ' a ' + t('{{plan.period}}') + ' per relationship'), ('On Free Trial', '1 relationship'), ('Paid', '0'), ('Paused', '1 · nothing lost')]), 'Your Plan', 'Only you see this. ' + t('{{copy.never_charged}}'), btn('Manage Payment', 'billing-trial.html', 'outline', 'card'), tone='bg-billing border-billing-line')
    main = head + f'<div class="grid gap-4 lg:grid-cols-[minmax(0,1fr)_20rem]"><div class="space-y-4">{card(steps, "Your Next Steps", "3 to do")}{card(rels, "Active Relationships", "Names follow your Name Pattern.")}</div><div class="space-y-4">{priv}{plan}</div></div>'
    add('dash-i', 'Party Dashboard · Initiator', GD, 'v22/dashboard.html', app_page('Start', main, active='start', width='max-w-6xl', crumbs='Start'), role='initiator', fam='v22role',
        note='Relationship names render through the token registry (user.display_relationship_name). Change the pattern in Studio · Tokens and this page follows.')

    first = page_head('Welcome', 'Welcome, Marcus', 'Let’s get your first relationship going. It takes a few minutes.', btn('Create Relationship', 'onboard-modal.html', icon='plus'), 'home') + checklist([
        (True, 'Create Your Account', '', ''), (True, 'Confirm Your Email', '', ''), (False, 'Pick a Template', 'Browse', '../app/relationship-templates.html'),
        (False, 'Invite the Other Person', 'Start', 'assisted-s1.html'), (False, 'Choose Your Notifications', 'Choose', 'settings-notifications.html'), (False, 'See Who Can See What', 'Read', 'privacy-center.html')]) + card(
        '<div class="flex flex-col items-center gap-3 py-6 text-center"><span class="flex size-12 items-center justify-center rounded-full bg-status-chip text-deep">' + ic('users', 'size-6') + '</span><p class="text-base font-semibold text-primary">No Relationships Yet</p><p class="max-w-sm text-sm text-muted-foreground">Start from a template. You set it up, they answer in private, then you both see the whole picture.</p>' + btn('Browse Templates', '../app/relationship-templates.html', 'outline') + '</div>', 'Your Relationships')
    add('dash-i-first', 'Party Dashboard · First Run (Checklist)', GD, 'v22/dashboard-first.html', app_page('Welcome', first, active='start', crumbs='Start'), role='initiator')

    # ---------- counterparty dashboard (no billing anywhere) ----------
    headc = page_head('Monday, Nov 16', 'Welcome Back, Elena', 'One thing to do.', '', 'home')
    stc = '<ul class="divide-y">' + step('Answer Round 1', 'Staying Close Through Busy Seasons · About 3 minutes · saves as you go', btn('Continue', '../app/assessment.html?role=counterparty', 'primary'), 'edit') + '</ul>'
    relc = '<ul class="divide-y">' + relrow('MR', 'initiator', 'Staying Close Through Busy Seasons', 'With Marcus · Brother–Sister', chip('Live', 'synch', '●') + chip('Your Turn', 'status', '◷'), btn('Open', '../app/relationship-detail.html?state=live&role=counterparty', 'outline'), '../app/relationship-detail.html?state=live&role=counterparty') + '</ul>'
    privc = card('<ul class="space-y-2 text-sm">' + ''.join(f'<li class="flex items-start gap-2">{ic(i, "mt-0.5 size-4 shrink-0 text-deep")}<span>{x}</span></li>' for i, x in [
        ('lock', 'Marcus can’t see your answers until you both finish.'), ('eyeoff', 'Marcus never sees your other relationships, if you have any.'), ('out', 'You can leave this relationship any time. Your answers leave with you if you haven’t both finished.')]) + '</ul>',
        'Your Privacy', 'Only the two of you are in this relationship.', btn('Open Privacy Center', 'privacy-center-c.html', 'outline', 'shield'))
    mainc = headc + f'<div class="grid gap-4 lg:grid-cols-[minmax(0,1fr)_20rem]"><div class="space-y-4">{card(stc, "Your Next Step")}{card(relc, "Your Relationships")}</div><div class="space-y-4">{privc}</div></div>'
    add('dash-c', 'Party Dashboard · Counterparty (No Billing)', GD, 'v22/dashboard-c.html', app_page('Start', mainc, role='counterparty', active='start', width='max-w-6xl', crumbs='Start'), role='counterparty', fam='v22role')
    firstc = (page_head('You’re In', 'Welcome, Elena', 'Marcus invited you to Staying Close Through Busy Seasons.', '', 'home') + card(
        '<ol class="space-y-3">' + ''.join(f'<li class="flex gap-3"><span class="flex size-7 shrink-0 items-center justify-center rounded-full bg-counterparty-tint text-xs font-semibold text-counterparty-ink">{n}</span><div><p class="font-medium text-primary">{a}</p><p class="text-sm text-muted-foreground">{b}</p></div></li>' for n, a, b in [
            (1, 'Answer in Private', 'Five Aspects, about 3 minutes. Saves as you go.'), (2, 'See Results Together', 'When you’ve both answered, your answers appear side by side.'), (3, 'Talk About One Thing', 'Start with the widest Gap. Chat stays inside this relationship.')]) + '</ol>',
        'How This Works', '', btn('See Who Can See What', 'privacy-center-c.html', 'outline', 'shield') + btn('Start Answering', '../app/assessment.html?role=counterparty', icon='arrow')))
    add('dash-c-first', 'Party Dashboard · Counterparty First Run', GD, 'v22/dashboard-c-first.html', app_page('Welcome', firstc, role='counterparty', active='start', crumbs='Start'), role='counterparty')

    # ---------- relationship admin (initiator) ----------
    perm_rows = [('Answer the Assessment', '✓', '✓'), ('Propose a Change to an Aspect', '✓', '✓'), ('Accept or Decline a Change', '✓', '✓'), ('Chat', '✓', '✓'), ('Rename the Relationship', '✓', '—'),
                 ('Resend or Cancel the Invite', '✓', '—'), ('See Payment', '✓', '—'), ('Export This Relationship', '✓', '✓'), ('Leave', '—', '✓'), ('Close for Both', '✓', '—')]
    perm = ('<div class="overflow-x-auto"><table class="w-full min-w-[20rem] text-sm"><thead><tr class="border-b text-left"><th class="py-2 pr-2 font-medium">Can</th><th class="px-2 py-2 font-medium">Marcus (You)</th><th class="px-2 py-2 font-medium">Elena</th></tr></thead><tbody class="divide-y">'
            + ''.join(f'<tr><td class="py-2 pr-2">{a}</td><td class="px-2 py-2">{("<span class=text-synch>✓ Yes</span>" if b == "✓" else "<span class=text-muted-foreground>— No</span>")}</td><td class="px-2 py-2">{("<span class=text-synch>✓ Yes</span>" if c == "✓" else "<span class=text-muted-foreground>— No</span>")}</td></tr>' for a, b, c in perm_rows) + '</tbody></table></div>')
    adm = (page_head('Relationship · Owner Tools', t('{{user.display_relationship_name}}'), 'Settings only you, as the person who set it up, can change.', btn('Back to Relationship', '../app/relationship-detail.html?state=live&role=initiator', 'outline', 'back'), 'sliders') +
      card(f'{field("ra-name", "Relationship Name", value=r("{{relationship.title}}"), hint="Elena sees the same name.")}{select("ra-pat", "Show It As", [("t", r("{{relationship.title}}")), ("n", r("{{initiator.first}} and {{counterparty.first}}")), ("l", r("{{initiator.first}} as {{initiator.label}} and {{counterparty.first}} as {{counterparty.label}}"))], "t", "Ready-made patterns from the token registry.")}',
           'Name and Display', None, btn('Save', None, attrs="data-toast='Saved'")) +
      card(perm, 'Who Can Do What', 'Roles are fixed in v2.2. See PM questions for custom roles.') +
      card(f'{toggle("ra-rem", "Answer Reminders for Elena", "Standard · every 2 days until she answers. She can turn them off.", True)}{toggle("ra-chat", "Chat", "On for both of you.", True)}{toggle("ra-anon", "Hide Last-Seen Times", "Neither of you sees when the other was last here.", True)}', 'Relationship Settings') +
      card(f'<p>Closing ends Stage 6 for both of you. Answers stay readable to both for {t("{{retention.deletion_grace_days}}")} days, then are removed. Elena gets one short email; it does not say why.</p>', 'Close Relationship', None, btn('Close Relationship', None, 'outline', 'x', attrs='data-dialog-open=close-dlg')) +
      dialog('close-dlg', 'Close This Relationship?', '<p>Stage 6 ends for both of you. You can download your answers first.</p>', btn('Cancel', None, 'ghost', attrs='data-dialog-close') + btn('Close Relationship', None, attrs="data-toast='Relationship Closed' data-dialog-close")))
    add('dash-admin', 'Relationship Owner Tools (Admin)', GD, 'v22/relationship-admin.html', app_page('Owner Tools', adm, active='rel', crumbs='My Relationships › Owner Tools'), role='initiator')

    # ---------- notifications ----------
    items = [('chat', 'Elena answered Round 1', 'Your results are ready in Staying Close Through Busy Seasons.', '2h', True, '../app/align.html'),
             ('edit', 'Elena proposed a change', 'Showing Up · new wording to review.', 'Yesterday', True, '../app/relationship-detail.html?state=live&role=initiator#aspects'),
             ('clock', 'Free trial ends in 3 days', 'Add a card to keep Stage 6 running in Staying Close Through Busy Seasons.', 'Mon', False, 'billing-trial.html'),
             ('key', 'New sign-in', 'Chrome on Mac · São Paulo, Brazil. Was this you?', 'Nov 14', False, 'settings-security.html')]
    def nlist(its): return '<ul class="divide-y">' + ''.join(f'<li><a href="{h}" class="flex gap-3 py-3 hover:bg-mist/60"><span class="mt-0.5">{ic(i, "size-5 text-deep")}</span><span class="min-w-0 flex-1"><span class="flex items-center gap-2 font-medium text-primary">{a}{chip("New", "status", "●") if u else ""}</span><span class="block text-sm text-muted-foreground">{b}</span></span><span class="shrink-0 text-xs text-muted-foreground">{w}</span></a></li>' for i, a, b, w, u, h in its) + '</ul>'
    acts = btn('Mark All Read', None, 'outline', 'check', attrs="data-toast='All Marked Read'") + btn('Notification Settings', 'settings-notifications.html', 'ghost', 'sliders')
    add('notif', 'Notifications · Inbox', GN, 'v22/notifications.html', app_page('Notifications', page_head('Inbox', 'Notifications', '2 new.', acts, 'bell') + card(nlist(items)), crumbs='Notifications'), role='initiator', fam='v22role')
    itc = [i for i in items[:2]] + [('heart', 'Marcus is waiting on your answers', 'No rush. About 3 minutes.', 'Sun', False, '../app/assessment.html?role=counterparty')]
    itc = [('chat', 'Results are ready', 'You both answered Round 1. See where you agree.', '2h', True, '../app/align.html'), itc[2]]
    add('notif-c', 'Notifications · Counterparty', GN, 'v22/notifications-c.html', app_page('Notifications', page_head('Inbox', 'Notifications', '1 new.', btn('Notification Settings', 'settings-notifications-c.html', 'ghost', 'sliders'), 'bell') + card(nlist(itc)), role='counterparty', crumbs='Notifications'), role='counterparty', fam='v22role')
    empty = card('<div class="flex flex-col items-center gap-3 py-10 text-center"><span class="flex size-12 items-center justify-center rounded-full bg-status-chip text-deep">' + ic('bell', 'size-6') + '</span><p class="text-base font-semibold text-primary">You’re All Caught Up</p><p class="max-w-sm text-sm text-muted-foreground">We’ll tell you here when someone answers, proposes a change or sends a message.</p>' + btn('Notification Settings', 'settings-notifications.html', 'outline') + '</div>')
    add('notif-empty', 'Notifications · Empty', GN, 'v22/notifications-empty.html', app_page('Notifications', page_head('Inbox', 'Notifications', '', '', 'bell') + empty, crumbs='Notifications'), role='initiator')

    # ---------- locked opinions / paused button (Walt #1354–#1365) ----------
    lk = (page_head('Round 1 · Aspect 3 of 5', 'Showing Up', 'When one of you needs something, how reliably does the other show up?', chip('Opinions Locked', 'small-gap', '🔒'), 'pause') +
      note('Answering Is Paused', 'This relationship is paused. Your answers are saved and locked until it resumes. ' + t('{{copy.nothing_lost}}'), 'small-gap') +
      card('<p class="flex items-center gap-1.5 font-medium text-primary">Showing Up ' + ic('lock', 'size-3.5 text-muted-foreground') + '</p><p class="text-xs text-muted-foreground">' + t('{{copy.aspect_locked_help}}') + '</p>'
           '<fieldset disabled class="space-y-2 opacity-70"><legend class="text-sm font-medium">Feel · How It Is Now</legend><div class="grid grid-cols-5 gap-1">' + ''.join(f'<span class="rounded-md border bg-scale-{n} py-2 text-center text-sm font-semibold {"ring-2 ring-action" if n == 3 else ""}">{n}</span>' for n in range(1, 6)) + '</div><p class="flex justify-between text-xs text-muted-foreground"><span>1 · Rarely</span><span>5 · Always</span></p></fieldset>',
           None, None, btn('Back to the Relationship', '../app/relationship-detail.html?state=trial-ended&role=initiator', 'ghost') + f'<button type="button" disabled aria-disabled="true" class="{BTN} {V["primary"]}">{ic("pause")}<span>Assessment Paused</span></button>'))
    add('as-locked', 'Assessment · Paused Button and Opinions Locked Chip', GN, 'v22/assessment-locked.html', app_page('Assessment Paused', lk, crumbs='Assessment'), role='initiator',
        note='Closes the 11-29 gap: disabled "Assessment Paused" button, "Opinions Locked" chip, Aspect help line (#1354–#1365, #1426).')
