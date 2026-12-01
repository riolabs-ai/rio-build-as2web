from kit import *
from reg import add
G = 'Settings (v2.2)'
GP = 'Privacy and Trust'

def tabs_for(role, cur):
    sfx = '-c' if role == 'counterparty' else ''
    items = [('profile', 'Profile', f'settings-profile{sfx}.html'), ('security', 'Sign-In and Security', f'settings-security{sfx}.html'), ('notifications', 'Notifications', f'settings-notifications{sfx}.html'),
             ('privacy', 'Privacy', f'settings-privacy{sfx}.html'), ('data', 'Your Data', f'settings-data{sfx}.html'), ('prefs', 'Preferences', f'settings-preferences{sfx}.html')]
    if role == 'initiator': items.insert(5, ('pay', 'Payment', 'billing-trial.html'))
    return tabs(items, cur)

def shell(role, cur, title, sub, body, dlg=''):
    me = 'Marcus Reyes' if role == 'initiator' else 'Elena Reyes'
    main = page_head(me, 'Account Settings', 'Your account, your privacy and your data.', '', 'sliders') + tabs_for(role, cur) + f'<div class="space-y-4">{body}</div>' + dlg
    return app_page('Account Settings · ' + title, main, role=role, active='settings', crumbs='Settings › ' + title)

def profile(role):
    first, last, em, ini, who = ('Marcus', 'Reyes', 'marcus.reyes@example.com', 'MR', 'initiator') if role == 'initiator' else ('Elena', 'Reyes', 'elena.reyes@example.com', 'ER', 'counterparty')
    other = 'Elena' if role == 'initiator' else 'Marcus'
    return (card(f'<div class="flex items-center gap-3">{avatar(ini, who, "size-14")}<div class="flex flex-wrap gap-2">{btn("Upload Photo", None, "outline")}{btn("Use Initials", None, "ghost")}</div></div>'
                 f'<div class="grid gap-4 sm:grid-cols-2">{field("p-first", "First Name", value=first, attrs="autocomplete=given-name")}{field("p-last", "Last Name", value=last, attrs="autocomplete=family-name")}</div>'
                 f'{field("p-email", "Email", "email", em, hint="Changing it sends a confirmation link to the new address. Until then, the old one keeps working.")}',
                 'Profile', f'How you appear to {other} and anyone else you align with.', btn('Save Profile', None, attrs="data-toast='Profile Saved'")) +
            card(f'<p class="text-sm">Other people only see your name inside relationships you share. Outside them you appear as <strong>{t("{{display.person}}")}</strong>, and only on an invite.</p>', 'What Others See', None))

def security(role):
    sess = [('monitor', 'Chrome on Mac', 'São Paulo, Brazil · This Device', 'Active Now', True), ('phone', 'Safari on iPhone', 'São Paulo, Brazil', 'Nov 15', False), ('monitor', 'Firefox on Windows', 'Campinas, Brazil', 'Nov 2', False)]
    rows = ''.join(f'<li class="flex flex-col gap-2 py-3 sm:flex-row sm:items-center">{ic(i, "size-5 shrink-0 text-deep")}<div class="min-w-0 flex-1"><p class="font-medium text-primary">{d}</p><p class="text-xs text-muted-foreground">{p} · {w}</p></div>'
                   + (chip('This Device', 'synch', '●') if cur else btn('Sign Out', None, 'outline', attrs="data-toast='Signed Out That Device'")) + '</li>' for i, d, p, w, cur in sess)
    return (card(f'<div class="grid gap-4 sm:grid-cols-2">{field("s-pw", "Current Password", "password", attrs="autocomplete=current-password")}{field("s-pw2", "New Password", "password", hint="At least 8 characters.", attrs="autocomplete=new-password")}</div>', 'Password', 'Changing it signs out your other devices.', btn('Change Password', None, attrs="data-toast='Password Changed'")) +
            card(f'{toggle("s-ml", "Sign In With an Email Link", "Get a one-time link instead of typing your password.", True, "data-pref=security.magic_link")}{toggle("s-2fa", "Two-Step Sign-In", "Ask for a code from an authenticator app on new devices.", False, "data-pref=security.two_step")}{toggle("s-alert", "New Sign-In Alerts", "Email me when my account is used on a new device.", True, "data-pref=security.alerts")}', 'Sign-In Options') +
            card(f'<ul class="divide-y">{rows}</ul>', 'Where You’re Signed In', 'Places are approximate, city level only.', btn('Sign Out Everywhere Else', None, 'outline', 'out', attrs="data-toast='Signed Out 2 Devices'")))

def notifications(role):
    ini = role == 'initiator'
    ev = [('n-ans', 'When They Answer', 'Results are ready once you both finish.', True), ('n-chg', 'Proposed Changes', 'Someone proposes new wording for an Aspect.', True), ('n-chat', 'Chat Messages', 'Grouped, at most one email an hour.', True), ('n-rem', 'Reminders to Answer', 'Gentle nudges until you answer. Never more than every 2 days.', True)]
    if ini: ev += [('n-trial', 'Free Trial and Payment', 'Trial ending, receipts and payment problems. Always on for payment problems.', True)]
    ev += [('n-sec', 'Security', 'New sign-ins and password changes. Always on.', True), ('n-news', 'Product News', 'A short monthly note. Off by default.', False)]
    rows = ''.join(f'<tr class="border-t"><td class="py-2.5 pr-2"><p class="font-medium text-primary">{a}</p><p class="text-xs text-muted-foreground">{b}</p></td>'
                   + ''.join(f'<td class="px-2 py-2.5 text-center"><input type="checkbox" aria-label="{a} by {ch}" class="size-4 accent-[hsl(var(--action))]" {"checked" if on and not (ch == "In-App" and k == "n-news") else ""} {"disabled" if k == "n-sec" and ch == "Email" else ""} data-pref="notify.{k}.{ch.lower()}"></td>' for ch in ('Email', 'In-App')) + '</tr>' for k, a, b, on in ev)
    table = f'<div class="overflow-x-auto"><table class="w-full min-w-[18rem] text-sm"><thead><tr class="text-left"><th class="py-2 pr-2 font-medium">Tell Me About</th><th class="px-2 py-2 text-center font-medium">Email</th><th class="px-2 py-2 text-center font-medium">In-App</th></tr></thead><tbody>{rows}</tbody></table></div>'
    return (card(table, 'What We Tell You', 'Saved as you change them.') +
            card(f'<div class="grid gap-4 sm:grid-cols-2">{select("n-dig", "Email Digest", [("off", "Off · One Email per Event"), ("daily", "Daily Summary"), ("weekly", "Weekly Summary")], "off", attrs="data-pref=notify.digest")}{select("n-quiet", "Quiet Hours", [("none", "None"), ("22-8", "10 PM to 8 AM"), ("21-9", "9 PM to 9 AM")], "22-8", "Uses your time zone (São Paulo).", attrs="data-pref=notify.quiet")}</div>', 'Timing'))

def privacy(role):
    other = 'Elena' if role == 'initiator' else 'Marcus'
    return (card(f'{toggle("pv-seen", "Hide When I Was Last Here", f"{other} won’t see your last-seen time.", True, "data-pref=privacy.hide_last_seen")}'
                 f'{toggle("pv-typing", "Hide Typing in Chat", "Nobody sees when you are typing.", False, "data-pref=privacy.hide_typing")}'
                 f'{toggle("pv-search", "Let People Who Know My Email Invite Me", "Turn off to only accept invite links you’re sent.", True, "data-pref=privacy.invitable")}', 'Visibility', 'Choices apply to every relationship.') +
            card(f'{toggle("pv-an", "Help Improve AlignSynch", "Share anonymous usage counts (pages opened, buttons pressed). Never your answers, names or chat.", False, "data-pref=privacy.analytics")}'
                 f'{toggle("pv-res", "Use My Answers in Research", "Off, and we never ask again unless you turn it on. Answers would be combined with thousands of others first.", False, "data-pref=privacy.research")}', 'Consent', 'Everything here is off unless you turn it on.') +
            note('Your Answers Are Sealed', t('{{copy.sealed}}') + ' <a class="text-deep underline" href="sealed-answers.html">How Sealing Works</a>', 'status', icon='lock') +
            f'<p class="text-sm">{btn("Open the Privacy Center", "privacy-center" + ("-c" if role == "counterparty" else "") + ".html", "outline", "shield")}</p>')

def data(role, variant=''):
    ini = role == 'initiator'
    exp = (note('Your Export Is Ready', f'A ZIP with your answers, chat and account details. The link works until {t("{{export.ready_until}}")}. ' + btn('Download ZIP · 184 KB', None, 'outline', 'download', attrs="data-toast='Download Started'"), 'synch') if variant == 'ready' else '')
    ret = [('Answers and Results', 'Kept while the relationship is open. After it closes, kept 30 days so you both can download, then removed.'), ('Chat', 'Same as answers.'), ('Invites Not Accepted', f'Removed {t("{{invite.expiry_days}}")} days after they expire.'), ('Sign-In History', 'Kept 90 days for security.')]
    if ini: ret.append(('Receipts', 'Kept as long as tax law needs. Never shown to the other person.'))
    rows = dl(ret)
    dlg = ''
    if variant == 'delete':
        dlg = dialog('del', 'Delete Your Account?', f'<p>We’ll schedule it for <strong>{t("{{account.deletion_date}}")}</strong>, {t("{{retention.deletion_grace_days}}")} days from today. Until then you can cancel and nothing changes.</p>'
                     f'<ul class="list-disc space-y-1 pl-5"><li>Your relationships close for both people on that date.</li><li>Answers you both finished stay readable to the other person for 30 days, then are removed.</li>' + ('<li>Any paid relationship stops renewing today.</li>' if ini else '') + '</ul>'
                     f'{field("del-confirm", "Type DELETE to Confirm", ph="DELETE", attrs="autocomplete=off")}', btn('Keep My Account', None, 'ghost', attrs='data-dialog-close') + btn('Schedule Deletion', 'account-deletion-scheduled' + ('' if ini else '-c') + '.html', 'primary', 'trash'), open_=True, alert=True)
    body = (exp + card(f'<p>Get everything you’ve put into AlignSynch: your answers, results, chat, templates and account details, as readable files (JSON and CSV) with a short guide.</p>', 'Download Your Data', 'Ready in a few minutes. We email you a link.', btn('Request Export', 'settings-data-export-ready' + ('' if ini else '-c') + '.html', 'outline', 'download', attrs="data-toast='Export Requested'")) +
            card(rows, 'How Long We Keep Things', 'Plain-language summary. The Privacy Policy has the full detail.') +
            card(f'<p>Deleting is scheduled, not instant: you get {t("{{retention.deletion_grace_days}}")} days to change your mind. Download your data first if you want a copy.</p>', 'Delete Your Account', None, btn('Delete Account', 'settings-data-delete' + ('' if ini else '-c') + '.html', 'outline', 'trash')))
    return body, dlg

def preferences(role):
    pat = [(p, r(p)) for p in ['{{relationship.title}}', '{{initiator.first}} and {{counterparty.first}}', '{{initiator.first}} as {{initiator.label}} and {{counterparty.first}} as {{counterparty.label}}', '{{template.name}} · {{counterparty.first}}']]
    return (card(f'<div class="grid gap-4 sm:grid-cols-2">{select("pf-tz", "Time Zone", [("America/Sao_Paulo", "São Paulo (UTC-3)"), ("America/New_York", "New York (UTC-5)"), ("Europe/Lisbon", "Lisbon (UTC+0)")], "America/Sao_Paulo", attrs="data-pref=user.time_zone")}'
                 f'{select("pf-date", "Date Format", [("MMM D, YYYY", "Nov 16, 2026"), ("D MMM YYYY", "16 Nov 2026"), ("YYYY-MM-DD", "2026-11-16")], "MMM D, YYYY", attrs="data-pref=user.date_format")}'
                 f'{select("pf-lang", "Language", [("en", "English"), ("pt", "Português (Coming Later)")], "en")}{select("pf-motion", "Motion", [("system", "Follow My Device"), ("reduce", "Reduce Motion")], "system", attrs="data-pref=user.motion")}</div>', 'Display', 'Saved as you change them.') +
            (card(f'{select("pf-pat", "Show Relationship Names As", pat, "{{relationship.title}}", "Applies to your lists, cards and emails. The other person keeps their own choice.", attrs="data-pref=user.name_pattern")}'
                  f'<div class="grid gap-4 sm:grid-cols-2">{field("pf-label", "My Usual Label", value="Brother", hint="Pre-fills new templates.", attrs="data-suggest=lexicon.party_labels data-pref=user.my_label autocomplete=off")}'
                  f'{select("pf-tol", "Default Alignment Tolerance", [("strict", "Strict"), ("standard", "Standard"), ("relaxed", "Relaxed")], "standard", attrs="data-pref=user.default_tolerance")}'
                  f'{select("pf-mode", "Default Mode", [("basic", "Basic Mode"), ("advanced", "Advanced Mode")], "basic", attrs="data-pref=user.default_mode")}'
                  f'{select("pf-rem", "Default Reminders", [("off", "Off"), ("gentle", "Gentle"), ("standard", "Standard")], "standard", attrs="data-pref=user.default_reminders")}</div>'
                  f'<div class="space-y-1.5"><label for="pf-note" class="text-sm font-medium">Starting Invite Note</label><textarea id="pf-note" rows="2" class="w-full rounded-md border border-input bg-background p-3 text-sm" data-pref="user.invite_note">{E(r("{{user.invite_note}}"))}</textarea><p class="text-xs text-muted-foreground">Use {{{{counterparty.first}}}} for their first name.</p></div>',
                  'Setup Defaults', 'Every new relationship and template starts from these. See them as tokens in Studio · Tokens.') if role == 'initiator' else
             card(f'{select("pf-pat", "Show Relationship Names As", pat[:2], "{{relationship.title}}", attrs="data-pref=user.name_pattern")}', 'Names')))

def build():
    for role in ('initiator', 'counterparty'):
        sfx, rl = ('', 'Initiator') if role == 'initiator' else ('-c', 'Counterparty')
        fam = 'v22role'
        add(f'set2-profile{sfx}', f'Settings · Profile ({rl})', G, f'v22/settings-profile{sfx}.html', shell(role, 'profile', 'Profile', 'Your name, photo and email.', profile(role)), role=role, fam=fam)
        add(f'set2-security{sfx}', f'Settings · Sign-In, Security and Devices ({rl})', G, f'v22/settings-security{sfx}.html', shell(role, 'security', 'Sign-In and Security', 'Password, sign-in options and devices.', security(role)), role=role, fam=fam)
        add(f'set2-notifications{sfx}', f'Settings · Notifications ({rl})', G, f'v22/settings-notifications{sfx}.html', shell(role, 'notifications', 'Notifications', 'What we tell you, and how.', notifications(role)), role=role, fam=fam)
        add(f'set2-privacy{sfx}', f'Settings · Privacy and Consent ({rl})', G, f'v22/settings-privacy{sfx}.html', shell(role, 'privacy', 'Privacy', 'Visibility and consent.', privacy(role)), role=role, fam=fam)
        b, _ = data(role); add(f'set2-data{sfx}', f'Settings · Your Data (Export, Retention, Delete) ({rl})', G, f'v22/settings-data{sfx}.html', shell(role, 'data', 'Your Data', 'Download, retention and deletion.', b), role=role, fam=fam)
        b, _ = data(role, 'ready'); add(f'set2-export-ready{sfx}', f'Settings · Data Export Ready ({rl})', G, f'v22/settings-data-export-ready{sfx}.html', shell(role, 'data', 'Your Data', 'Download, retention and deletion.', b), role=role)
        b, d = data(role, 'delete'); add(f'set2-delete{sfx}', f'Settings · Delete Account Dialog ({rl})', G, f'v22/settings-data-delete{sfx}.html', shell(role, 'data', 'Your Data', 'Download, retention and deletion.', b, d), role=role)
        add(f'set2-prefs{sfx}', f'Settings · Preferences and Defaults ({rl})', G, f'v22/settings-preferences{sfx}.html', shell(role, 'prefs', 'Preferences', 'Display and setup defaults.', preferences(role)), role=role, fam=fam)
        # deletion scheduled (grace period)
        ban = (f'<div class="border-b border-small-gap/30 bg-small-gap-tint px-4 py-2.5 text-sm lg:px-6" role="status"><div class="mx-auto flex max-w-content flex-wrap items-center gap-2">{ic("clock", "size-4 text-small-gap")}'
               f'<span class="font-medium text-primary">Account Deletion Scheduled for {t("{{account.deletion_date}}")}.</span><span>You can cancel until then.</span>{btn("Cancel Deletion", "settings-data" + sfx + ".html", "outline", attrs="data-toast=\'Deletion Cancelled. Nothing Changed.\'")}</div></div>')
        body = (page_head('Account', 'Deletion Scheduled', f'Your account will be deleted on {t("{{account.deletion_date}}")}.', '', 'trash') +
                card(dl([('Today', 'You can use everything as normal'), (t('{{account.deletion_date}}'), 'Account, sign-ins and preferences removed'), ('Same Day', 'Your relationships close for both people'), ('30 Days Later', 'Answers you both finished are removed')]) +
                     '<p class="text-sm text-muted-foreground">We sent a confirmation email and will remind you 3 days before.</p>', 'What Happens and When', None, btn('Download My Data', 'settings-data-export-ready' + sfx + '.html', 'outline', 'download') + btn('Cancel Deletion', 'settings-data' + sfx + '.html', attrs="data-toast='Deletion Cancelled'")))
        add(f'acct-deletion-scheduled{sfx}', f'Account Deletion · Grace Period ({rl})', G, f'v22/account-deletion-scheduled{sfx}.html', app_page('Deletion Scheduled', body, role=role, banner=ban, crumbs='Settings › Deletion', active='settings'), role=role)
    gone = (f'<div class="mx-auto flex min-h-screen max-w-md flex-col items-center justify-center gap-4 px-4 text-center"><img src="../app/alignsynch-icon.png" alt="" class="size-10"><h1 class="text-2xl font-bold text-primary">Your Account Has Been Deleted.</h1>'
            f'<p class="text-base">Thanks for trying AlignSynch. We removed your account and sign-ins. You can create a new account any time.</p><div class="flex flex-wrap justify-center gap-2">{btn("Go to Home", "../site/01-home/index.html", "outline")}{btn("Start Free", "sign-up.html")}</div></div>')
    add('acct-deleted', 'Account Deleted (Final)', G, 'v22/account-deleted.html', bare_page('Account Deleted', gone), note='Decided copy (#1428): "Your account has been deleted."')
