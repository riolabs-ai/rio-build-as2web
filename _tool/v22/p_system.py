from kit import *
from reg import add
G = 'System States and Notifications'
GS = 'Help and Support (CSX)'

def state_page(icon, kicker, title, body, actions, tone='bg-status-chip text-deep'):
    return (f'<div class="mx-auto flex min-h-[70vh] max-w-lg flex-col items-center justify-center gap-4 px-4 py-12 text-center"><span class="flex size-14 items-center justify-center rounded-full {tone}">{ic(icon, "size-7")}</span>'
            f'<p class="text-xs font-semibold uppercase tracking-wider text-deep">{kicker}</p><h1 class="text-2xl font-bold tracking-tight text-primary sm:text-3xl">{title}</h1><p class="text-base">{body}</p><div class="flex flex-wrap justify-center gap-2">{actions}</div></div>')

def build():
    add('err-404', '404 · Page Not Found', G, 'v22/404.html', public_page('Page Not Found', state_page('compass', 'Not Found', 'This Page Isn’t Here', 'We couldn’t find that page. Check the address, or go back home.', btn('Go Home', '../site/01-home/index.html') + btn('Browse Templates', '../app/relationship-templates.html', 'outline'))))
    add('err-500', 'Something Went Wrong (Server Error)', G, 'v22/error.html', bare_page('Something Went Wrong', state_page('alert', 'Error', 'Something Went Wrong on Our Side', 'It’s not you. Your answers are saved. Try again in a minute; if it keeps happening, tell us and quote code AS-5F2C.',
        btn('Try Again', 'dashboard.html', icon='refresh') + btn('Contact Support', 'help-contact.html', 'outline'))))
    add('err-offline', 'You’re Offline', G, 'v22/offline.html', bare_page('Offline', state_page('wifi', 'Offline', 'You’re Offline', 'We’ll keep what you typed and save it when you’re back online.', btn('Try Again', 'dashboard.html', icon='refresh'))))
    add('err-invite-expired', 'Invite Link Expired · Counterparty', G, 'v22/invite-expired.html', bare_page('Invite Expired', state_page('clock', 'Invite', 'This Invite Has Expired', 'Invites work for 14 days. Ask Marcus to send a new one; we’ve let him know you tried.', btn('Go to Home', '../site/01-home/index.html', 'outline'))), role='counterparty')
    add('err-invite-used', 'Invite Already Used · Counterparty', G, 'v22/invite-used.html', bare_page('Invite Used', state_page('checkc', 'Invite', 'You’ve Already Joined', 'This invite was accepted. Sign in to open the relationship. ' + t('{{copy.come_back}}'), btn('Sign In', 'sign-in.html'))), role='counterparty')
    tnf = state_page('layout', 'Templates', t('{{copy.template_not_found}}'), 'It may have been archived, or the link is mistyped. Templates you saved are in My Templates.', btn('Browse the Library', '../app/templates.html?tab=library') + btn('My Templates', '../app/templates.html?tab=mine', 'outline'))
    add('tpl-not-found', 'Template Not Found', G, 'v22/template-not-found.html', app_page('Template Not Found', tnf, active='tpl', crumbs='Templates'), role='initiator', note='Closes the #1261 copy gap: "We couldn’t find that template."')
    tnfp = state_page('layout', 'Templates', t('{{copy.template_not_found}}'), 'It may have been retired, or the link is mistyped. Every current template is in the catalog.', btn('See All Templates', '../app/relationship-templates.html'))
    add('tpl-not-found-pub', 'Template Not Found · Public', G, 'v22/template-not-found-public.html', public_page('Template Not Found', tnfp))
    # share card (invite link preview)
    og = (f'<div class="mx-auto max-w-3xl p-4"><p class="mb-2 text-xs font-semibold uppercase tracking-wider text-deep">Link Preview · 1200 × 630 · Shown When the Invite Link Is Pasted in a Chat App</p>'
          f'<div class="relative aspect-[1200/630] w-full overflow-hidden rounded-lg border bg-primary text-primary-foreground shadow-sm"><div class="absolute inset-0 flex flex-col justify-between p-[6%]">'
          f'<div class="flex items-center gap-2"><img src="../app/alignsynch-icon.png" alt="" class="size-[8%] min-w-6 rounded bg-white p-0.5"><span class="text-[clamp(12px,2.6vw,24px)] font-bold">AlignSynch</span></div>'
          f'<div><p class="text-[clamp(16px,4.6vw,44px)] font-bold leading-tight">Marcus Invited You to Align</p><p class="mt-[2%] text-[clamp(11px,2.2vw,20px)] text-pale">Brother–Sister · 5 Aspects · About 3 Minutes · Private Until You Both Finish</p></div>'
          f'<div class="flex h-[3%] gap-1" aria-hidden="true">' + ''.join(f'<span class="flex-1 rounded-full bg-scale-{n}"></span>' for n in range(1, 6)) + '</div></div></div>'
          f'<p class="mt-3 text-sm text-muted-foreground">No relationship name, note or email address appears in the preview, so a forwarded link reveals nothing personal.</p></div>')
    add('touch-og', 'Invite Link Preview Card (Open Graph)', G, 'v22/share-card.html', bare_page('Link Preview', og), note='Touchpoint: the preview chat apps show for an invite link. No personal data in it.')

    # ---------- help / CSX ----------
    def help_page(role):
        rq = '-c' if role == 'counterparty' else ''
        topics = [('rocket', 'Getting Started', 'Templates, the six stages and your first invite'), ('lock', 'Privacy and Sealed Answers', 'Who sees what, and when'), ('users', 'Inviting and Joining', 'Links, reminders and expired invites'),
                  ('chat', 'Results and Talking', 'In Synch, Small Gap, Gap and the Next Step'), ('sliders', 'Your Account', 'Sign-in, email, export and deletion')]
        if role == 'initiator': topics.insert(4, ('card', 'Free Trial and Payment', 'Trial, Extra Week, receipts and cancelling'))
        tiles = ''.join(f'<a href="help-article{rq}.html" class="flex gap-3 rounded-lg border bg-card p-4 shadow-sm hover:bg-mist">{ic(i if i in ICON else "compass", "mt-0.5 size-5 shrink-0 text-deep")}<span><span class="block font-semibold text-primary">{a}</span><span class="block text-sm text-muted-foreground">{b}</span></span></a>' for i, a, b in topics)
        main = (page_head('Help and Support', 'How Can We Help?', 'Answers in plain words. A real person replies within one working day.', '', 'help') +
                f'<div class="relative"><label for="h-q" class="sr-only">Search Help</label>{ic("search", "pointer-events-none absolute left-3 top-1/2 size-4 -translate-y-1/2 text-muted-foreground")}<input id="h-q" type="search" placeholder="Search, e.g. Who can see my answers?" class="{INPUT} pl-9"></div>'
                f'<div class="grid gap-3 sm:grid-cols-2">{tiles}</div>' +
                card('<ul class="divide-y">' + ''.join(f'<li><a class="flex items-center justify-between gap-2 py-2.5 text-primary hover:underline" href="help-article{rq}.html">{q}{ic("arrow", "size-4 text-muted-foreground")}</a></li>' for q in (['Who Can See My Answers?', 'What Happens When the Free Trial Ends?', 'How Do I Resend or Cancel an Invite?', 'How Do I Download My Data?'] if role == 'initiator' else ['Who Can See My Answers?', 'How Do I Leave a Relationship?', 'How Do I Download My Data?'])) + '</ul>', 'Popular Questions') +
                card('<p>Tell us what happened. Include the page you were on; we never ask for your password.</p>', 'Still Stuck?', None, btn('Contact Support', f'help-contact{rq}.html', icon='mail')))
        return app_page('Help and Support', main, role=role, active='help', width='max-w-4xl', crumbs='Help and Support')
    add('sup-help', 'Help Center · Initiator', GS, 'v22/help.html', help_page('initiator'), role='initiator', fam='v22role')
    add('sup-help-c', 'Help Center · Counterparty (No Payment Topic)', GS, 'v22/help-c.html', help_page('counterparty'), role='counterparty', fam='v22role')
    def article(role):
        rq = '-c' if role == 'counterparty' else ''
        other = 'Elena' if role == 'initiator' else 'Marcus'
        body = (f'<nav class="text-sm text-muted-foreground"><a class="text-deep hover:underline" href="help{rq}.html">Help</a> › Privacy and Sealed Answers</nav>' + page_head('Privacy and Sealed Answers', 'Who Can See My Answers?', 'Updated Nov 2026 · 2 minute read', '', 'lock') +
                card(f'<p>{t("{{copy.sealed}}")}</p><p>While you answer, {other} sees only that you’re “Waiting on Answers”. Once you’ve both submitted, your answers appear side by side for both of you, at the same moment.</p><p>Nobody outside the relationship can see it exists. AlignSynch staff can only open an account to fix a problem you report, and every look is logged.</p>'
                     f'<div class="flex flex-wrap gap-2">{btn("Open the Privacy Center", "privacy-center" + rq + ".html", "outline", "shield")}</div>') +
                card('<p class="font-medium text-primary">Was This Helpful?</p><div class="flex gap-2">' + btn('Yes', None, 'outline', 'check', attrs="data-toast='Thanks for Telling Us'") + btn('Not Really', f'help-contact{rq}.html', 'outline') + '</div>'))
        return app_page('Who Can See My Answers?', body, role=role, active='help', width='max-w-3xl', crumbs='Help › Article')
    add('sup-article', 'Help Article · Who Can See My Answers', GS, 'v22/help-article.html', article('initiator'), role='initiator', fam='v22role')
    add('sup-article-c', 'Help Article · Counterparty', GS, 'v22/help-article-c.html', article('counterparty'), role='counterparty', fam='v22role')
    def contact(role):
        rq = '-c' if role == 'counterparty' else ''
        topics = [('start', 'Getting Started'), ('invite', 'Inviting and Joining'), ('privacy', 'Privacy or Safety'), ('account', 'My Account'), ('bug', 'Something Isn’t Working')]
        if role == 'initiator': topics.insert(3, ('pay', 'Free Trial or Payment'))
        f = (f'<form class="space-y-4" data-mock-submit="help-sent{rq}.html" novalidate>{select("c-topic", "Topic", topics, "privacy")}'
             f'{select("c-rel", "Which Relationship? (Optional)", [("", "None"), ("busy", "Staying Close Through Busy Seasons")], "busy")}'
             f'<div class="space-y-1.5"><label for="c-msg" class="text-sm font-medium">What Happened?</label><textarea id="c-msg" rows="5" required class="w-full rounded-md border border-input bg-background p-3 text-sm" placeholder="Tell us what you did and what you saw."></textarea><p class="flex items-center gap-1 text-xs font-medium text-gap" data-err="c-msg" hidden>{ic("alert", "size-3.5")}Tell us a little about it.</p></div>'
             f'<label class="flex items-start gap-2 text-sm"><input type="checkbox" class="mt-0.5 size-4 accent-[hsl(var(--action))]"><span>Let Support Open This Relationship to Help</span></label><p class="-mt-2 pl-6 text-xs text-muted-foreground">Off by default. Lasts 7 days, logged, and you can end it in Settings. Your sealed answers stay sealed.</p>'
             f'<div class="flex justify-end">{submit("Send to Support", full=False)}</div></form>')
        return app_page('Contact Support', page_head('Help and Support', 'Contact Support', 'A real person replies within one working day, by email.', '', 'mail') + card(f, None), role=role, active='help', width='max-w-2xl', crumbs='Help › Contact')
    add('sup-contact', 'Contact Support · Form', GS, 'v22/help-contact.html', contact('initiator'), role='initiator', fam='v22role')
    add('sup-contact-c', 'Contact Support · Counterparty', GS, 'v22/help-contact-c.html', contact('counterparty'), role='counterparty', fam='v22role')
    sent = lambda rq, role: app_page('Message Sent', state_page('checkc', 'Help and Support', 'We Got Your Message', 'Case AS-24817. We reply by email within one working day. You can add details by replying to that email.', btn('Back to Help', f'help{rq}.html', 'outline') + btn('Go to Start', 'dashboard' + rq + '.html'), 'bg-synch-tint text-synch'), role=role, active='help', crumbs='Help › Sent')
    add('sup-sent', 'Contact Support · Sent', GS, 'v22/help-sent.html', sent('', 'initiator'), role='initiator', fam='v22role')
    add('sup-sent-c', 'Contact Support · Sent (Counterparty)', GS, 'v22/help-sent-c.html', sent('-c', 'counterparty'), role='counterparty', fam='v22role')
