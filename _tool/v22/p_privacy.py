from kit import *
from reg import add
G = 'Privacy and Trust'

def matrix(role):
    me, other = ('You (Marcus)', 'Elena') if role == 'initiator' else ('You (Elena)', 'Marcus')
    rows = [('Your name and the relationship name', 'yes', 'yes', 'Shown inside the relationship only'),
            ('That this relationship exists', 'yes', 'yes', 'Nobody else, ever'),
            ('Your answers, while either of you is still answering', 'yes', 'no', 'Sealed until you both finish'),
            ('Your answers, after you both finish', 'yes', 'yes', 'Side by side, Aspect by Aspect'),
            ('Chat messages', 'yes', 'yes', 'Only the two of you'),
            ('Your other relationships', 'yes', 'no', 'Never shared'),
            ('Your email address', 'yes', 'invite', 'Only the person who invited you knows it')]
    if role == 'initiator': rows.append(('Payment, plan and receipts', 'yes', 'no', 'Only you; the person you invite never sees it'))
    def cell(v):
        return {'yes': '<span class="inline-flex items-center gap-1 text-synch">✓ Sees</span>', 'no': '<span class="inline-flex items-center gap-1 text-muted-foreground">— Never</span>',
                'invite': '<span class="inline-flex items-center gap-1 text-deep">◐ Only If They Invited You</span>'}[v]
    if role == 'initiator':
        rows = [(a, b, c if a != 'Your email address' else 'yes', d if a != 'Your email address' else 'Elena already has it from your invite') for a, b, c, d in rows]
    body = ''.join(f'<tr class="border-t align-top"><td class="py-2.5 pr-2 font-medium text-primary">{a}</td><td class="px-2 py-2.5">{cell(b)}</td><td class="px-2 py-2.5">{cell(c)}</td><td class="hidden py-2.5 pl-2 text-muted-foreground sm:table-cell">{d}</td></tr>' for a, b, c, d in rows)
    return f'<div class="overflow-x-auto"><table class="w-full min-w-[19rem] text-sm"><thead><tr class="text-left"><th class="py-2 pr-2 font-medium">What</th><th class="px-2 py-2 font-medium">{me}</th><th class="px-2 py-2 font-medium">{other}</th><th class="hidden py-2 pl-2 font-medium sm:table-cell">Note</th></tr></thead><tbody>{body}</tbody></table></div>'

def center(role):
    sfx = '' if role == 'initiator' else '-c'
    pillars = ''.join(f'<div class="rounded-lg border bg-card p-4 shadow-sm"><p class="flex items-center gap-2 font-semibold text-primary">{ic(i, "size-5 text-deep")}{a}</p><p class="mt-1 text-sm">{b}</p></div>' for i, a, b in [
        ('lock', 'Sealed Answers', 'Neither of you sees the other’s answers until you have both answered.'), ('eyeoff', 'Private Relationships', 'Only the two people in a relationship know it exists.'),
        ('heart', 'No Selling, No Ads', 'We never sell your data or show it to advertisers.'), ('download', 'Yours to Take or Delete', 'Download everything, or delete your account, from Settings.')])
    main = (page_head('Privacy Center', 'Who Can See What', 'Plain answers about your answers.', btn('Privacy Settings', f'settings-privacy{sfx}.html', 'outline', 'sliders'), 'shield') +
            f'<div class="grid gap-3 sm:grid-cols-2">{pillars}</div>' +
            card(matrix(role), 'In Staying Close Through Busy Seasons', 'Every relationship works the same way.') +
            card('<ol class="space-y-3">' + ''.join(f'<li class="flex gap-3"><span class="flex size-7 shrink-0 items-center justify-center rounded-full bg-status-chip text-xs font-semibold text-deep">{n}</span><div><p class="font-medium text-primary">{a}</p><p class="text-sm text-muted-foreground">{b}</p></div></li>' for n, a, b in [
                (1, 'You Answer', 'Your answers save as you go, visible only to you.'), (2, 'You Submit', 'Your answers are sealed for this round. You can’t be shown them early, and neither can we in the app.'),
                (3, 'They Finish', 'The seal opens for both of you at the same moment.'), (4, 'You Talk', 'Results and chat stay inside the relationship.')]) + '</ol>', 'How Sealing Works', None, btn('Read More', 'sealed-answers' + sfx + '.html', 'ghost', 'arrow')) +
            card(f'<div class="grid gap-2 sm:grid-cols-3">{btn("Download Your Data", f"settings-data{sfx}.html", "outline", "download")}{btn("Consent Choices", f"settings-privacy{sfx}.html", "outline", "checkc")}{btn("Delete Your Account", f"settings-data{sfx}.html", "outline", "trash")}</div>', 'Your Controls') +
            card('<ul class="space-y-2 text-sm">' + ''.join(f'<li class="flex gap-2">{ic("shield", "mt-0.5 size-4 shrink-0 text-deep")}<span>{x}</span></li>' for x in [
                'Encrypted on the way to us.', 'There is no switch that lets support open your account. We help from account details and what you choose to show us.', 'Sign-in places are shown at city level only, to you.', 'If someone is unsafe, reach out to local help first. AlignSynch is not crisis support.']) + '</ul>', 'How We Protect It'))
    return app_page('Privacy Center', main, role=role, active='settings', width='max-w-4xl', crumbs='Settings › Privacy Center')

def sealed(role):
    other = 'Elena' if role == 'initiator' else 'Marcus'
    st = [('You Answer', 'Visible to you only', 'status', '✎'), ('You Submit', 'Sealed', 'small-gap', '🔒'), (f'{other} Submits', 'Sealed', 'small-gap', '🔒'), ('Both Done', 'Open to both', 'synch', '✓')]
    tl = '<ol class="grid gap-2 sm:grid-cols-4">' + ''.join(f'<li class="rounded-md border bg-background p-3"><p class="text-xs text-muted-foreground">Step {i}</p><p class="font-medium text-primary">{a}</p><p class="mt-1">{chip(b, tn, ic_)}</p></li>' for i, (a, b, tn, ic_) in enumerate(st, 1)) + '</ol>'
    faq = ''.join(f'<details class="group border-t py-3"><summary class="cursor-pointer font-medium text-primary">{q}</summary><p class="mt-2 text-sm">{a}</p></details>' for q, a in [
        (f'Can {other} see that I’ve started?', f'{other} sees “Waiting on Answers”, never which Aspect you’re on or what you picked.'),
        ('Can I change an answer after I submit?', 'Not for this round. Start a new round later to answer again; earlier rounds stay as they were.'),
        (f'What if {other} never finishes?', 'Your answers stay sealed. Nobody sees them. You can leave the relationship and they leave with you.'),
        ('Can AlignSynch support read them?', 'No. There is no support switch to open your account. We help from account details and what you choose to show us.')])
    main = page_head('Privacy', 'How Sealed Answers Work', t('{{copy.sealed}}'), '', 'lock') + card(tl, 'The Four Steps') + card(faq, 'Questions People Ask')
    return app_page('Sealed Answers', main, role=role, active='settings', crumbs='Settings › Privacy Center › Sealed Answers')

def build():
    add('prv-center', 'Privacy Center · Initiator', G, 'v22/privacy-center.html', center('initiator'), role='initiator', fam='v22role')
    add('prv-center-c', 'Privacy Center · Counterparty (No Billing Row)', G, 'v22/privacy-center-c.html', center('counterparty'), role='counterparty', fam='v22role')
    add('prv-sealed', 'Sealed Answers Explained · Initiator', G, 'v22/sealed-answers.html', sealed('initiator'), role='initiator', fam='v22role')
    add('prv-sealed-c', 'Sealed Answers Explained · Counterparty', G, 'v22/sealed-answers-c.html', sealed('counterparty'), role='counterparty', fam='v22role')
    # consent at join (counterparty)
    cons = (f'<section class="space-y-5 rounded-lg border bg-card p-5 shadow-sm sm:p-6"><div class="space-y-1.5"><p class="text-xs font-semibold uppercase tracking-wider text-deep">Before You Join</p><h1 class="text-2xl font-bold tracking-tight text-primary">What You’re Agreeing To</h1>'
            f'<p class="text-base">Marcus invited you to <strong>Staying Close Through Busy Seasons</strong>.</p></div>'
            f'<ul class="space-y-2.5 text-sm">' + ''.join(f'<li class="flex gap-2">{ic(i, "mt-0.5 size-4 shrink-0 text-deep")}<span>{x}</span></li>' for i, x in [
                ('lock', 'Your answers stay sealed until you have both answered.'), ('eye', 'Marcus sees your name and, once you both finish, your answers.'), ('eyeoff', 'Nobody else sees this relationship.'), ('out', 'You can leave any time from Members.')]) + '</ul>'
            f'<div class="space-y-2 rounded-md border bg-paper p-3"><label class="flex items-start gap-2 text-sm"><input type="checkbox" checked class="mt-0.5 size-4 accent-[hsl(var(--action))]"><span>I Agree to the <a class="text-deep underline" href="../site/07-legal/wireframe.html">Terms</a> and <a class="text-deep underline" href="../site/07-legal/wireframe-privacy.html">Privacy Policy</a></span></label>'
            f'<label class="flex items-start gap-2 text-sm"><input type="checkbox" class="mt-0.5 size-4 accent-[hsl(var(--action))]"><span>Anonymous Usage Counts (Optional)</span></label></div>'
            f'<div class="flex flex-col gap-2 sm:flex-row sm:justify-between">{btn("Decline", "../app/counterparty-join.html?step=1#decline", "ghost")}{btn("Accept and Join", "dashboard-c-first.html", icon="check")}</div></section>')
    add('prv-consent', 'Consent at Join · Counterparty', G, 'v22/consent.html', auth_page('Before You Join', cons), role='counterparty', note='Sits between Join Step 2 and Step 3. Optional consents are off by default.')
    # public trust page
    sec = lambda h, b: f'<section class="space-y-2"><h2 class="text-xl font-semibold text-primary">{h}</h2>{b}</section>'
    tr = (f'<div class="bg-paper"><div class="mx-auto max-w-content px-4 py-12 lg:px-6"><p class="text-xs font-semibold uppercase tracking-wider text-deep">Privacy and Safety</p><h1 class="mt-2 max-w-2xl text-3xl font-bold tracking-tight text-primary sm:text-4xl">Honest Answers Need a Safe Place.</h1>'
          f'<p class="mt-3 max-w-2xl text-lg">AlignSynch is built so you can say what you really think. Here’s exactly how we keep it private.</p><div class="mt-6 flex flex-wrap gap-2">{btn("Start Free", "../app/relationship-templates.html")}{btn("Read the Privacy Policy", "../site/07-legal/wireframe-privacy.html", "outline")}</div></div></div>'
          f'<div class="mx-auto grid max-w-content gap-8 px-4 py-10 lg:grid-cols-2 lg:px-6">'
          + sec('Sealed Until You Both Finish', f'<p>{t("{{copy.sealed}}")} Nobody gets a head start, and nobody can peek.</p>')
          + sec('Two People, No Audience', '<p>A relationship is visible only to the two people in it. No profiles, no feeds, no search.</p>')
          + sec('We Don’t Sell Data', f'<p>{t("{{copy.no_sell}}")} We make money one way: {t("{{plan.price}}")} a {t("{{plan.period}}")} from the person who sets up a relationship, after a free week. The person they invite never pays.</p>')
          + sec('You Can Leave and Take It With You', '<p>Download everything as plain files, or delete your account. Deleting is scheduled with a grace period, so a mistake can be undone.</p>')
          + sec('How We Protect It', '<p>Encryption in transit, sign-in alerts, a list of your devices, and no support switch that opens your account. We only publish a protection here once engineering has confirmed it.</p>')
          + sec('Not Crisis Support', '<p>AlignSynch helps everyday conversations. If someone is unsafe, reach out to local help first.</p>') + '</div>')
    add('pub-trust', 'Privacy and Safety (Public Trust Page)', G, 'v22/trust.html', public_page('Privacy and Safety', tr), note='Trust copy for the public site; linked from every v2.2 footer.')
