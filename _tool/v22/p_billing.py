from kit import *
from reg import add
G = 'Billing Lifecycle (Initiator Only)'
P = '{{plan.price}}'
STAT = {
 'trial': ('Free Trial · 3 Days Left', 'billing', '◷'), 'extra': ('Extra Week · 5 Days Left', 'billing', '◷'), 'paid': ('Live · Paid', 'synch', '●'), 'renew': ('Live · Renews Dec 19', 'synch', '●'),
 'failed': ('Payment Problem · Retrying', 'gap', '⟳'), 'final': ('Payment Problem · Last Try', 'gap', '◆'), 'cancel': ('Live · Paid', 'synch', '●'), 'cancelled': ('Ends Dec 19 · Won’t Renew', 'small-gap', '◷'),
 'winback': ('Paused · Plan Ended', 'small-gap', '⏸'), 'react': ('Live · Paid', 'synch', '●')}
def timeline(cur):
    steps = [('accept', 'Elena Accepted', 'Nov 12 · trial starts'), ('trial', 'Free Trial', '7 days'), ('extra', 'Extra Week', 'Optional, once'), ('paid', 'Card Added', 'First charge'), ('renew', 'Renews Monthly', 'Cancel any time')]
    order = {'trial': 1, 'extra': 2, 'paid': 3, 'renew': 4, 'failed': 4, 'final': 4, 'cancel': 4, 'cancelled': 4, 'winback': 4, 'react': 4}[cur]
    out = ''
    for i, (k, a, b) in enumerate(steps):
        if cur in ('paid', 'renew', 'failed', 'final', 'cancel', 'cancelled', 'winback', 'react') and k == 'extra': b = 'Not needed'
        state = 'done' if i < order else ('now' if i == order else 'next')
        dot = {'done': 'bg-synch-mark text-white', 'now': 'bg-action text-action-foreground', 'next': 'bg-line text-muted-foreground'}[state]
        out += f'<li class="flex items-start gap-2 sm:flex-col sm:items-center sm:text-center"><span class="flex size-6 shrink-0 items-center justify-center rounded-full text-xs font-semibold {dot}" aria-hidden="true">{"✓" if state == "done" else i + 1}</span><span><span class="block text-sm font-medium {"text-primary" if state != "next" else "text-muted-foreground"}">{a}</span><span class="block text-xs text-muted-foreground">{b}</span></span><span class="sr-only">{ {"done": "Done", "now": "Now", "next": "Next"}[state] }</span></li>'
    return f'<ol class="grid gap-3 sm:grid-cols-5" aria-label="Plan Timeline">{out}</ol>'

def membership(state):
    w, tn, i = STAT[state]
    card_ = {'trial': 'None on file', 'extra': 'None on file', 'winback': 'Visa ending 4242 · not charged'}.get(state, t('{{billing.card}}'))
    rows = [('Status', chip(w, tn, i)), ('Plan', 'Basic · ' + t(P) + ' / ' + t('{{plan.period}}') + ' · ' + t('{{plan.covers}}')), ('Card', card_)]
    rows += {'trial': [('Trial Ends', t('{{trial.end_date}}'))], 'extra': [('Extra Week Ends', t('{{extra_week.end_date}}'))], 'paid': [('First Charge', 'Nov 19, 2026 · ' + t(P)), ('Next Charge', t('{{billing.next_date}}'))],
             'renew': [('Next Charge', t('{{billing.next_date}}') + ' · ' + t(P))], 'failed': [('Charge Failed', 'Dec 19, 2026'), ('Next Try', t('{{billing.retry_date}}')), ('Stage 6 Pauses If Unpaid', t('{{billing.pause_date}}'))],
             'final': [('Last Try Failed', 'Dec 24, 2026'), ('Stage 6 Pauses', t('{{billing.pause_date}}'))], 'cancel': [('Next Charge', t('{{billing.next_date}}'))],
             'cancelled': [('Runs Until', t('{{billing.next_date}}')), ('Then', 'Stage 6 pauses · nothing deleted')], 'winback': [('Ended', 'Dec 19, 2026'), ('Your Data', 'All saved')], 'react': [('Restarted', 'Today'), ('Next Charge', 'Jan 16, 2027')]}[state]
    return (f'<div class="flex items-start gap-3">{avatar("ER", "counterparty")}<div class="min-w-0 flex-1"><p class="font-semibold text-primary">{t("{{user.display_relationship_name}}")}</p><p class="text-xs text-muted-foreground">With Elena · Brother–Sister</p></div></div>' + dl(rows))

def page(state, title, sub, top, actions, extra='', dlg=''):
    main = (page_head('Payment', title, sub, '', 'card') + top +
            card(timeline(state), 'Where This Relationship Is') +
            card(membership(state), 'Membership', 'Each relationship has its own plan. ' + t('{{copy.never_charged}}'), actions, tone='bg-billing border-billing-line') + extra +
            card(history(state), 'Receipts', 'Download a PDF for any charge.') + dlg)
    return app_page('Payment · ' + title, main, active='pay', crumbs='Payment')

def history(state):
    if state in ('trial', 'extra'): return '<p class="text-sm text-muted-foreground">No charges yet. You only pay for a relationship after its free trial, and only if you add a card.</p>'
    rows = [('Nov 19, 2026', 'Basic · Staying Close Through Busy Seasons', t(P), ('Paid', 'synch', '✓'))]
    if state in ('failed', 'final'): rows.insert(0, ('Dec 19, 2026', 'Basic · Staying Close Through Busy Seasons', t(P), ('Not Paid Yet', 'gap', '⟳')))
    if state in ('renew', 'cancel', 'cancelled', 'winback'): rows.insert(0, ('Dec 19, 2026', 'Basic · Staying Close Through Busy Seasons', t(P), ('Upcoming', 'status', '◷') if state != 'winback' else ('Not Renewed', 'neutral', '—')))
    if state == 'react': rows.insert(0, ('Dec 16, 2026', 'Basic · Restarted', t(P), ('Paid', 'synch', '✓')))
    return ('<div class="overflow-x-auto"><table class="w-full min-w-[19rem] text-sm"><thead><tr class="border-b text-left"><th class="py-2 pr-2 font-medium">Date</th><th class="hidden px-2 py-2 font-medium sm:table-cell">For</th><th class="px-2 py-2 font-medium">Amount</th><th class="px-2 py-2 font-medium">Status</th><th class="py-2 pl-2"><span class="sr-only">Receipt</span></th></tr></thead><tbody class="divide-y">'
            + ''.join(f'<tr><td class="py-2.5 pr-2 whitespace-nowrap">{d}</td><td class="hidden px-2 py-2.5 sm:table-cell">{f}</td><td class="px-2 py-2.5">{a}</td><td class="px-2 py-2.5">{chip(*s)}</td><td class="py-2.5 pl-2 text-right">{"<a class=\'text-deep underline\' href=\'../emails/receipt.html\'>PDF</a>" if s[0] == "Paid" else ""}</td></tr>' for d, f, a, s in rows) + '</tbody></table></div>')

def card_dialog(id='card-dlg', open_=False):
    body = (f'<div class="space-y-3">{field("cd-name", "Name on Card", value="Marcus Reyes", attrs="autocomplete=cc-name")}{field("cd-num", "Card Number", ph="1234 1234 1234 1234", attrs="inputmode=numeric autocomplete=cc-number")}'
            f'<div class="grid grid-cols-2 gap-3">{field("cd-exp", "Expiry", ph="MM / YY", attrs="autocomplete=cc-exp")}{field("cd-cvc", "CVC", ph="123", attrs="inputmode=numeric autocomplete=cc-csc")}</div></div>'
            f'<p class="flex items-center gap-1.5 text-xs text-muted-foreground">{ic("lock", "size-3.5")}Prototype only. Nothing is charged. Card details go straight to the payment processor; AlignSynch never stores the number.</p>')
    return dialog(id, 'Add a Card', body, btn('Cancel', None, 'ghost', attrs='data-dialog-close') + btn('Save Card', 'billing-card-added.html', attrs="data-toast='Card Added. Stage 6 Keeps Running.'"), open_=open_)

def build():
    add_c = btn('Add a Card', None, attrs='data-dialog-open=card-dlg', icon='card')
    add('bill-trial', 'Billing · Free Trial Running', G, 'v22/billing-trial.html', page('trial', 'Your Free Trial', t('{{copy.trial_starts}}').replace('starts', 'started') if False else 'Elena accepted on Nov 12, so your 7 free days are running.',
        note('3 Days Left', 'Add a card before ' + t('{{trial.end_date}}') + ' to keep Stage 6 running. If you don’t, Stage 6 pauses and you can take one free Extra Week. ' + t('{{copy.nothing_lost}}'), 'billing'), add_c, dlg=card_dialog()), role='initiator')
    add('bill-extra', 'Billing · Extra Week Running', G, 'v22/billing-extra-week.html', page('extra', 'Your Extra Week', 'Your one free Extra Week is running.',
        note('Last Free Week', 'It ends ' + t('{{extra_week.end_date}}') + '. Add a card any time to keep going; you’re charged when the Extra Week ends.', 'billing'), add_c, dlg=card_dialog()), role='initiator')
    add('bill-card-added', 'Billing · Live (Card Added)', G, 'v22/billing-card-added.html', page('paid', 'Card Added', 'Stage 6 keeps running. Thanks, Marcus.',
        note('You’re All Set', 'We charge ' + t(P) + ' on ' + t('{{billing.next_date}}') + ' and every month after. We email a reminder 3 days before. Cancel any time.', 'synch'),
        btn('Change Card', None, 'outline', attrs='data-dialog-open=card-dlg') + btn('Cancel Plan', 'billing-cancel.html', 'ghost'), dlg=card_dialog()), role='initiator', note='Closes the 11-29 "Live (Card Added)" gap.')
    add('bill-renewal', 'Billing · Renewal Coming Up', G, 'v22/billing-renewal.html', page('renew', 'Renews in 3 Days', 'Your next charge is ' + t(P) + ' on ' + t('{{billing.next_date}}') + '.',
        note('Renewal Reminder', 'No action needed. Change your card or cancel before ' + t('{{billing.next_date}}') + ' if you want.', 'status', icon='clock'), btn('Change Card', None, 'outline', attrs='data-dialog-open=card-dlg') + btn('Cancel Plan', 'billing-cancel.html', 'ghost'), dlg=card_dialog()), role='initiator')
    add('bill-failed', 'Billing · Payment Didn’t Go Through (Dunning 1)', G, 'v22/billing-failed.html', page('failed', 'Payment Didn’t Go Through', 'Your card was declined on Dec 19. Stage 6 is still running.',
        note('Please Update Your Card', 'We’ll try again on ' + t('{{billing.retry_date}}') + '. If it still doesn’t work by ' + t('{{billing.pause_date}}') + ', Stage 6 pauses. ' + t('{{copy.nothing_lost}}'), 'gap', btn('Update Card', None, attrs='data-dialog-open=card-dlg')),
        btn('Update Card', None, attrs='data-dialog-open=card-dlg', icon='card') + btn('Try Again Now', None, 'outline', 'refresh', attrs="data-toast='Trying Again…' data-then='billing-reactivated.html'"), dlg=card_dialog()), role='initiator', note='No red: payment problems use the amber Gap tone with an icon and a word.')
    add('bill-final', 'Billing · Last Try Before Pause (Dunning 3)', G, 'v22/billing-final-notice.html', page('final', 'Stage 6 Pauses on Dec 26', 'The last try on Dec 24 didn’t go through.',
        note('Last Notice', 'Update your card before ' + t('{{billing.pause_date}}') + ' to keep Stage 6 running. Elena gets a short note that Stage 6 is paused; it never says why.', 'gap', btn('Update Card', None, attrs='data-dialog-open=card-dlg')),
        btn('Update Card', None, attrs='data-dialog-open=card-dlg', icon='card'), dlg=card_dialog()), role='initiator')
    cancel_body = (f'<p>Your plan runs until <strong>{t("{{billing.next_date}}")}</strong>. After that, Stage 6 pauses for both of you. {t("{{copy.nothing_lost}}")}</p>'
                   f'<fieldset class="space-y-2"><legend class="text-sm font-medium">Why Are You Cancelling? (Optional)</legend>' + ''.join(f'<label class="flex items-center gap-2 text-sm"><input type="radio" name="why" class="size-4 accent-[hsl(var(--action))]">{x}</label>' for x in ['We Said What We Needed to Say', 'Too Expensive', 'The Other Person Stopped Answering', 'Something Didn’t Work', 'Other']) + '</fieldset>'
                   f'<p class="text-xs text-muted-foreground">Elena isn’t told you cancelled. If Stage 6 pauses, she gets the same short pause note as always.</p>')
    cdlg = dialog('cancel-dlg', 'Cancel Your Plan?', cancel_body, btn('Keep My Plan', None, 'ghost', attrs='data-dialog-close') + btn('Cancel Plan', 'billing-cancelled.html', 'primary'), open_=True, alert=True)
    add('bill-cancel', 'Billing · Cancel (Reason, What Happens)', G, 'v22/billing-cancel.html', page('cancel', 'Your Plan', 'Live · Paid.', '', btn('Cancel Plan', None, 'outline', attrs='data-dialog-open=cancel-dlg'), dlg=cdlg), role='initiator')
    add('bill-cancelled', 'Billing · Cancelled, Runs to Period End', G, 'v22/billing-cancelled.html', page('cancelled', 'Cancelled', 'Stage 6 runs until ' + t('{{billing.next_date}}') + '.',
        note('Changed Your Mind?', 'Keep your plan with one click. Nothing will be charged until ' + t('{{billing.next_date}}') + '.', 'small-gap', btn('Keep My Plan', 'billing-card-added.html', attrs="data-toast='Plan Kept'")), btn('Keep My Plan', 'billing-card-added.html', attrs="data-toast='Plan Kept'")), role='initiator')
    add('bill-winback', 'Billing · Paused After Cancel (Win-Back)', G, 'v22/billing-winback.html', page('winback', 'Pick Up Where You Left Off', 'Your plan ended on Dec 19. Everything is saved.',
        note('Everything Is Still Here', 'Your answers, results and chat with Elena are saved. Restart to reopen Stage 6 for both of you; you’re charged ' + t(P) + ' today.', 'small-gap', btn('Restart Plan', 'billing-reactivated.html', icon='play', attrs="data-toast='Plan Restarted'")),
        btn('Restart Plan', 'billing-reactivated.html', icon='play', attrs="data-toast='Plan Restarted'")), role='initiator', note='No Extra Week after a paid plan, and no discount offered. Both are PM questions.')
    add('bill-reactivated', 'Billing · Reactivated', G, 'v22/billing-reactivated.html', page('react', 'Welcome Back', 'Stage 6 is open again for both of you.',
        note('Restarted', 'Charged ' + t(P) + ' today. Next charge Jan 16, 2027. Elena gets a short note that Stage 6 resumed.', 'synch'), btn('Open the Relationship', '../app/relationship-detail.html?state=live&role=initiator', icon='arrow')), role='initiator')
    # counterparty guard
    g = (f'<div class="mx-auto max-w-md py-10 text-center"><span class="mx-auto flex size-12 items-center justify-center rounded-full bg-status-chip text-deep">{ic("compass", "size-6")}</span><h1 class="mt-4 text-2xl font-bold text-primary">Nothing to See Here</h1>'
         f'<p class="mt-2 text-base">This page belongs to the person who set up the relationship. Your relationships and answers are on Start.</p><div class="mt-5 flex justify-center">{btn("Go to Start", "dashboard-c.html")}</div></div>')
    add('bill-c-guard', 'Billing URL Opened by the Counterparty (Guard)', G, 'v22/billing-c.html', app_page('Not Available', g, role='counterparty', crumbs='Start'), role='counterparty', note='If a Counterparty opens a payment link, they see a neutral page with no plan, trial or price words.')
    # relationship detail payment tab, live with card added
    rd = (f'<nav class="text-sm text-muted-foreground"><a class="text-deep hover:underline" href="../app/my-relationships.html">My Relationships</a> › {t("{{user.display_relationship_name}}")}</nav>'
          + page_head('With Elena · Brother–Sister', t('{{user.display_relationship_name}}'), 'Stage 6 · Align · Round 1 results are in.', chip('Live', 'synch', '●'), 'users')
          + tabs([('ov', 'Overview', '../app/relationship-detail.html?state=live&role=initiator'), ('as', 'Aspects', '../app/relationship-detail.html?state=live&role=initiator#aspects'), ('mem', 'Members', '../app/relationship-detail.html?state=live&role=initiator#members'), ('pay', 'Payment', 'rd-live-card-added.html'), ('own', 'Owner Tools', 'relationship-admin.html')], 'pay')
          + card(membership('paid'), 'Payment', 'Only you see this tab.', btn('Manage Payment', 'billing-card-added.html', 'outline'), tone='bg-billing border-billing-line') + card(history('paid'), 'Receipts'))
    add('rd-live-card', 'Relationship Detail · Live (Card Added) · Payment Tab', G, 'v22/rd-live-card-added.html', app_page('Staying Close · Payment', rd, active='rel', crumbs='My Relationships › Payment'), role='initiator', note='The Live (Card Added) state for Relationship Detail, missing from the v2.0 prototype.')
