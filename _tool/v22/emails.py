"""Lifecycle emails. Source of truth: emails/emails.json (tokens unresolved). Each emails/<id>.html is a rendered sample
(tokens resolved with the prototype sample data). Table layout, inline styles, 600px, no scripts, no red."""
import json, os, html
from tokens import resolve
C = dict(primary='#37474f', fg='#363d49', muted='#4f5d6b', border='#c5d0d5', paper='#f7f9fa', deep='#276a80', white='#ffffff',
         status='#f2f8f9', status_line='#c9e2e7', billing='#f2f7f4', billing_line='#c8dccf', billing_ink='#2d6549', gap='#fdeddc', gap_ink='#7f5219', gap_line='#f3d2ae',
         small='#fdf5d6', small_ink='#665624', small_line='#ecdca0', synch='#e8f6ec', synch_ink='#2f6a4b', synch_line='#b9dcc4')
TONES = {'status': (C['status'], C['status_line'], C['deep'], 'ℹ'), 'billing': (C['billing'], C['billing_line'], C['billing_ink'], '◷'), 'gap': (C['gap'], C['gap_line'], C['gap_ink'], '◆'),
         'small': (C['small'], C['small_line'], C['small_ink'], '⏸'), 'synch': (C['synch'], C['synch_line'], C['synch_ink'], '✓'), 'lock': (C['status'], C['status_line'], C['deep'], '🔒')}
def E(id, name, aud, flow, trigger, subject, pre, kicker, heading, body, button=None, facts=None, note=None, second=None, group='Account'):
    return dict(id=id, name=name, audience=aud, flow=flow, trigger=trigger, subject=subject, preheader=pre, kicker=kicker, heading=heading, body=body, button=button, facts=facts or [], note=note, secondary=second, group=group)
SEALED = ('lock', '{{copy.sealed}}')
EMAILS = [
 # account
 E('verify-email', 'Confirm Your Email', 'member', 'sign-up-and-verify', 'Standalone sign-up completed', 'Confirm your email for {{product.name}}', 'One click and you’re set.', 'Account', 'Confirm Your Email',
   ['Hi {{initiator.first}}, press the button to confirm this is your email. It keeps your invites and results safe.', 'The link works for 24 hours.'], ('Confirm Email', 'alignsynch.com/verify'), second='Didn’t sign up? Ignore this email and nothing happens.'),
 E('welcome', 'Welcome', 'member', 'sign-up-and-verify', 'Email confirmed', 'Welcome to {{product.name}}, {{initiator.first}}', 'Your first relationship takes a few minutes.', 'Welcome', 'Welcome, {{initiator.first}}',
   ['Pick a template, invite one person, and you’ll each answer in private. When you’re both done, you see where you agree and where to talk.'], ('Browse Templates', 'alignsynch.com/templates'), note=SEALED),
 E('magic-link', 'Sign-In Link', 'member', 'sign-in-security', 'Sign-in link requested', 'Your {{product.name}} sign-in link', 'Works once, for 15 minutes.', 'Sign In', 'Here’s Your Sign-In Link',
   ['Press the button to sign in. Or type this code: <strong style="font-size:18px;letter-spacing:3px">{{auth.code}}</strong>'], ('Sign In', 'alignsynch.com/auth/link'), second='We never ask for your password by email. Didn’t ask for this? You can ignore it.'),
 E('password-reset', 'Reset Your Password', 'member', 'sign-in-security', 'Password reset requested', 'Reset your {{product.name}} password', 'The link works for 1 hour.', 'Password', 'Reset Your Password',
   ['Someone asked to reset the password for {{initiator.email}}. If it was you, choose a new one below.'], ('Choose a New Password', 'alignsynch.com/reset'), second='Didn’t ask? Ignore this email; your password stays the same.'),
 E('password-changed', 'Password Changed', 'member', 'sign-in-security', 'Password changed', 'Your {{product.name}} password was changed', 'Your other devices were signed out.', 'Security', 'Your Password Was Changed',
   ['Your password was changed on {{security.when}} from {{security.device}}. Other devices were signed out.'], ('Review Security', 'alignsynch.com/settings/security'), note=('status', 'Wasn’t you? Reset your password now and contact support.')),
 E('new-sign-in', 'New Sign-In Alert', 'member', 'sign-in-security', 'Sign-in from a new device', 'New sign-in to {{product.name}}', '{{security.device}} · {{security.place}}', 'Security', 'Was This You?',
   ['We noticed a sign-in from a new device.'], ('Review Devices', 'alignsynch.com/settings/security'), facts=[('Device', '{{security.device}}'), ('Place (Approximate)', '{{security.place}}'), ('When', '{{security.when}}')], second='If it was you, there’s nothing to do.'),
 # relationship
 E('invitation', 'Invitation', 'counterparty', 'counterparty-invite-and-join', 'Initiator sends the invite (Stage 5)', '{{initiator.first}} invited you to a {{template.name}} assessment', '{{initiator.first}}: “{{invite.note}}”', 'Invitation', '{{initiator.first}} Invited You to Align',
   ['This is {{initiator.first}}’s invitation to answer {{template.name}}: a short set of statements about the two of you. You each answer in private, then see the results together.', '<em style="color:{muted}">“{{invite.note}}”</em>'],
   ('See the Invitation', '{{invite.url}}'), facts=[('Template', '{{template.name}}'), ('Aspects', '{{template.aspect_count}} · about 3 minutes'), ('Link Works Until', '{{invite.expires}}')], note=SEALED, second='Not for you? Decline in one click from the invitation page; {{initiator.first}} isn’t told why.', group='Relationship'),
 E('invitation-reminder', 'Invitation Reminder', 'counterparty', 'counterparty-invite-and-join', '2 days before the invite expires', 'Your invitation expires in 2 days', '{{initiator.first}} is still hoping you’ll join.', 'Reminder', 'Your Invitation Expires in 2 Days',
   ['{{initiator.first}} invited you to {{template.name}}. The link works until {{invite.expires}}.'], ('See the Invitation', '{{invite.url}}'), note=SEALED, group='Relationship'),
 E('invite-expired', 'Invite Expired (to Initiator)', 'initiator', 'counterparty-invite-and-join', 'Invite link expired unanswered', 'Your invite to {{counterparty.first}} expired', 'Send a new one any time.', 'Invite', 'Your Invite to {{counterparty.first}} Expired',
   ['{{counterparty.first}} didn’t open the invite to {{user.display_relationship_name}} before it expired. Your setup is saved as a Draft.'], ('Send a New Invite', 'alignsynch.com/r/busy'), note=('billing', 'Your free trial hasn’t started. It starts only when {{counterparty.first}} accepts.'), group='Relationship'),
 E('counterparty-joined', 'Counterparty Joined', 'initiator', 'counterparty-invite-and-join', 'Counterparty accepts', '{{counterparty.first}} joined — your assessment can start', 'Your 7 days free start today.', 'Joined', '{{counterparty.first}} Joined',
   ['{{counterparty.first}} accepted your invite to {{user.display_relationship_name}}. You can both answer now.', 'Your {{trial.days}} days free start today.'], ('Start Answering', 'alignsynch.com/r/busy/answer'), note=SEALED, group='Relationship'),
 E('results-ready', 'Results Ready', 'both', 'create-relationship', 'Both parties submitted', 'Your results are ready', 'You both answered {{session.round}}.', 'Stage 6 · Align', 'Your Results Are Ready',
   ['You both answered {{session.round}} of {{user.display_relationship_name}}. Your answers now appear side by side.'], ('See Results', 'alignsynch.com/r/busy/align'), facts=[('Result', '{{gap.summary}}'), ('Next Step', 'Talk about {{gap.widest}}')], group='Relationship'),
 E('change-proposed', 'Aspect Change Proposed', 'both', 'create-relationship', 'A party proposes new Aspect wording', 'A change to review in {{user.display_relationship_name}}', 'New wording for Showing Up.', 'Aspects', 'A Change to Review',
   ['{{counterparty.first}} proposed new wording for <strong>Showing Up</strong>. Accept it, or keep the original. Answers already given stay as they were.'], ('Review the Change', 'alignsynch.com/r/busy/aspects'), group='Relationship'),
 E('paused-initiator', 'Stage 6 Paused (Initiator)', 'initiator', 'trial-and-extra-week', 'Trial or Extra Week ends without a card', 'Your trial ended — Stage 6 is paused', 'Nothing was deleted.', 'Paused', 'Stage 6 Is Paused',
   ['Your free trial for {{user.display_relationship_name}} ended. {{copy.nothing_lost}}', 'Add a card to resume, or take one free Extra Week.'], ('Add a Card', 'alignsynch.com/payment'), second='Prefer a free week first? <a href="#" style="color:{deep}">Get 7 More Days Free</a>', group='Relationship'),
 E('paused-counterparty', 'Stage 6 Paused (Counterparty)', 'counterparty', 'trial-and-extra-week', 'Same moment as the Initiator’s pause email', 'Stage 6 is paused for now', 'You’ll hear when it resumes.', 'Paused', 'Stage 6 Is Paused for Now',
   ['Stage 6 of {{user.display_relationship_name}} is paused for now. Your answers are saved. You’ll hear from us when it resumes.'], None, note=SEALED, group='Relationship'),
 E('resumed-counterparty', 'Stage 6 Resumed (Counterparty)', 'counterparty', 'cancel-and-win-back', 'Relationship resumes', 'Stage 6 is open again', 'Pick up where you left off.', 'Resumed', 'Stage 6 Is Open Again',
   ['{{user.display_relationship_name}} is open again. Everything you answered is where you left it.'], ('Open the Relationship', 'alignsynch.com/r/busy'), group='Relationship'),
 # billing (initiator only)
 E('trial-ending', 'Trial Ending Soon', 'initiator', 'trial-and-extra-week', '2 days before the trial ends', 'Your free trial ends {{trial.end_date}}', 'Add a card to keep Stage 6 running.', 'Free Trial', 'Your Free Trial Ends {{trial.end_date}}',
   ['Your {{trial.days}}-day free trial for {{user.display_relationship_name}} ends on {{trial.end_date}}.', '{{copy.then_price}} If you don’t, Stage 6 pauses. {{copy.nothing_lost}}'], ('Add a Card', 'alignsynch.com/payment'), note=('billing', '{{copy.never_charged}}'), group='Billing'),
 E('extra-week-started', 'Extra Week Started', 'initiator', 'trial-and-extra-week', 'Initiator takes the Extra Week', 'Your Extra Week has started', 'Stage 6 is open until {{extra_week.end_date}}.', 'Extra Week', 'Your Extra Week Has Started',
   ['Stage 6 of {{user.display_relationship_name}} is open again until {{extra_week.end_date}}. This is your one free Extra Week.'], ('Add a Card Any Time', 'alignsynch.com/payment'), group='Billing'),
 E('extra-week-ending', 'Extra Week Ending', 'initiator', 'trial-and-extra-week', '2 days before the Extra Week ends', 'Your Extra Week ends {{extra_week.end_date}}', 'Last free days.', 'Extra Week', 'Your Extra Week Ends {{extra_week.end_date}}',
   ['After {{extra_week.end_date}}, Stage 6 pauses unless you add a card. {{copy.nothing_lost}}'], ('Add a Card', 'alignsynch.com/payment'), group='Billing'),
 E('receipt', 'Receipt (Card Added or Renewal)', 'initiator', 'card-added-and-renewal', 'Successful charge', 'Receipt {{billing.receipt_no}} · {{plan.price}}', 'Thanks for keeping Stage 6 running.', 'Receipt', 'Thanks, {{initiator.first}}',
   ['We charged {{billing.card}} for {{user.display_relationship_name}}.'], ('Download PDF', 'alignsynch.com/payment/receipts'), facts=[('Receipt', '{{billing.receipt_no}}'), ('Plan', '{{plan.name}} · {{plan.covers}}'), ('Amount', '{{plan.price}}'), ('Next Charge', '{{billing.next_date}}')], group='Billing'),
 E('renewal-upcoming', 'Renewal Reminder', 'initiator', 'card-added-and-renewal', '3 days before renewal', 'Renews {{billing.next_date}} · {{plan.price}}', 'No action needed.', 'Renewal', 'Renews in 3 Days',
   ['{{user.display_relationship_name}} renews on {{billing.next_date}} for {{plan.price}}, charged to {{billing.card}}.'], ('Manage Payment', 'alignsynch.com/payment'), second='Cancel any time before {{billing.next_date}} and you won’t be charged.', group='Billing'),
 E('payment-failed', 'Payment Didn’t Go Through (Dunning 1)', 'initiator', 'failed-payment-dunning', 'Charge declined (day 0)', 'Your payment didn’t go through', 'Stage 6 is still running.', 'Payment', 'Your Payment Didn’t Go Through',
   ['We couldn’t charge {{billing.card}} for {{user.display_relationship_name}}. Stage 6 is still running.', 'We’ll try again on {{billing.retry_date}}.'], ('Update Card', 'alignsynch.com/payment'), note=('gap', 'If it still doesn’t work by {{billing.pause_date}}, Stage 6 pauses. {{copy.nothing_lost}}'), group='Billing'),
 E('payment-final', 'Last Notice Before Pause (Dunning 3)', 'initiator', 'failed-payment-dunning', 'Final retry failed', 'Stage 6 pauses on {{billing.pause_date}}', 'Update your card to keep going.', 'Payment', 'Stage 6 Pauses on {{billing.pause_date}}',
   ['The last try didn’t go through. Update your card before {{billing.pause_date}} to keep Stage 6 running.', '{{counterparty.first}} only gets a short note that Stage 6 is paused; it never says why.'], ('Update Card', 'alignsynch.com/payment'), group='Billing'),
 E('cancelled', 'Plan Cancelled', 'initiator', 'cancel-and-win-back', 'Initiator cancels', 'Your plan is cancelled', 'Stage 6 runs until {{billing.next_date}}.', 'Cancelled', 'Your Plan Is Cancelled',
   ['{{user.display_relationship_name}} stays open until {{billing.next_date}}. After that Stage 6 pauses for both of you. {{copy.nothing_lost}}'], ('Keep My Plan', 'alignsynch.com/payment'), group='Billing'),
 E('win-back', 'Win-Back', 'initiator', 'cancel-and-win-back', '14 days after the plan ended', 'Everything with {{counterparty.first}} is still here', 'Pick up where you left off.', 'Still Here', 'Pick Up Where You Left Off',
   ['Your answers, results and chat in {{user.display_relationship_name}} are saved. Restart to reopen Stage 6 for both of you.'], ('Restart Plan', 'alignsynch.com/payment'), second='This is the only reminder we’ll send. <a href="#" style="color:{deep}">Stop these emails</a>.', group='Billing'),
 E('reactivated', 'Plan Restarted', 'initiator', 'cancel-and-win-back', 'Initiator restarts', 'Welcome back — Stage 6 is open', 'Charged {{plan.price}} today.', 'Restarted', 'Welcome Back, {{initiator.first}}',
   ['Stage 6 of {{user.display_relationship_name}} is open again for both of you.'], ('Open the Relationship', 'alignsynch.com/r/busy'), facts=[('Charged Today', '{{plan.price}}'), ('Next Charge', 'Jan 16, 2027')], group='Billing'),
 # data
 E('export-ready', 'Data Export Ready', 'member', 'data-export', 'Export finished', 'Your {{product.name}} data is ready', 'Download until {{export.ready_until}}.', 'Your Data', 'Your Export Is Ready',
   ['Your answers, results, chat and account details are ready as plain files (JSON and CSV) with a short guide.'], ('Download ZIP', 'alignsynch.com/settings/data'), note=('status', 'For your safety the link works until {{export.ready_until}} and only after you sign in.'), group='Data'),
 E('deletion-scheduled', 'Account Deletion Scheduled', 'member', 'account-deletion', 'Deletion requested', 'Your account will be deleted on {{account.deletion_date}}', 'You can cancel until then.', 'Your Data', 'Deletion Scheduled',
   ['We’ll delete your account on {{account.deletion_date}}, {{retention.deletion_grace_days}} days from now. Until then, everything works as normal and you can cancel.'], ('Cancel Deletion', 'alignsynch.com/settings/data'), second='Want a copy first? Download your data from Settings.', group='Data'),
 E('deletion-reminder', 'Deletion in 3 Days', 'member', 'account-deletion', '3 days before deletion', 'Your account will be deleted in 3 days', 'Last chance to cancel or download.', 'Your Data', 'Deletion in 3 Days',
   ['Your account will be deleted on {{account.deletion_date}}.'], ('Cancel Deletion', 'alignsynch.com/settings/data'), group='Data'),
 E('account-deleted', 'Account Deleted', 'member', 'account-deletion', 'Deletion ran', 'Your account has been deleted', 'Thanks for trying {{product.name}}.', 'Your Data', 'Your Account Has Been Deleted.',
   ['We removed your account and sign-ins. Relationships you were in are closed. This is the last email we’ll send.'], None, group='Data'),
 E('relationship-closed-counterparty', 'Relationship Closed (Counterparty)', 'counterparty', 'account-deletion', 'Other party closes or deletes', '{{user.display_relationship_name}} has closed', 'You can download your answers for 30 days.', 'Closed', 'This Relationship Has Closed',
   ['{{user.display_relationship_name}} has closed. Your answers stay readable to you for 30 days. Download them from the relationship any time before then.'], ('Open and Download', 'alignsynch.com/r/busy'), group='Relationship'),
]
def render(e):
    R = lambda s: resolve(s).replace('{muted}', C['muted']).replace('{deep}', C['deep'])
    cp = e['audience'] == 'counterparty'
    btn = ''
    if e['button']:
        btn = (f'<table role="presentation" cellpadding="0" cellspacing="0" style="margin:24px 0 8px"><tr><td style="background:{C["primary"]};border-radius:6px">'
               f'<a href="https://{html.escape(R(e["button"][1]))}" style="display:inline-block;padding:12px 20px;font:600 15px/1 Inter,Arial,sans-serif;color:#ffffff;text-decoration:none">{R(e["button"][0])}</a></td></tr></table>')
    facts = ''
    if e['facts']:
        facts = f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:16px 0;border-top:1px solid {C["border"]}">' + ''.join(
            f'<tr><td style="padding:9px 0;border-bottom:1px solid {C["border"]};color:{C["muted"]};font-size:14px">{R(a)}</td><td style="padding:9px 0;border-bottom:1px solid {C["border"]};text-align:right;font-weight:600;font-size:14px;color:{C["fg"]}">{R(b)}</td></tr>' for a, b in e['facts']) + '</table>'
    nt = ''
    if e['note']:
        bg, ln, ink, icon = TONES[e['note'][0]]
        nt = f'<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="margin:16px 0"><tr><td style="background:{bg};border:1px solid {ln};border-radius:8px;padding:12px 14px;font-size:14px;line-height:1.5;color:{C["fg"]}"><span style="color:{ink};font-weight:700">{icon}</span>&nbsp; {R(e["note"][1])}</td></tr></table>'
    body = ''.join(f'<p style="margin:0 0 14px;font-size:16px;line-height:1.55;color:{C["fg"]}">{R(p)}</p>' for p in e['body'])
    sec = f'<p style="margin:12px 0 0;font-size:13px;line-height:1.5;color:{C["muted"]}">{R(e["secondary"])}</p>' if e['secondary'] else ''
    foot = R('{{email.footer}}') if not cp else R('You get this because {{initiator.first}} invited you to {{product.name}}. {{copy.no_sell}}')
    scale = ''.join(f'<td width="20%" style="height:4px;background:{c}"></td>' for c in ['#f2bc9f', '#f1cc95', '#e9daa2', '#cbd9a6', '#acd0b4'])
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="color-scheme" content="light">
<title>{html.escape(R(e["subject"]))}</title>
<!-- AlignSynch v2.2 email · id: {e["id"]} · audience: {e["audience"]} · flow: {e["flow"]} · trigger: {html.escape(e["trigger"])}. Source with unresolved tokens: emails/emails.json -->
<style>@media (max-width:620px){{.wrap{{width:100%!important}}.pad{{padding:20px!important}}}}</style></head>
<body style="margin:0;padding:0;background:{C["paper"]};font-family:Inter,Arial,sans-serif;color:{C["fg"]}">
<div style="display:none;max-height:0;overflow:hidden">{html.escape(R(e["preheader"]))}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="background:{C["paper"]}"><tr><td align="center" style="padding:24px 12px">
<table role="presentation" class="wrap" width="600" cellpadding="0" cellspacing="0" style="width:600px;max-width:100%;background:#ffffff;border:1px solid {C["border"]};border-radius:8px;overflow:hidden">
<tr><td><table role="presentation" width="100%" cellpadding="0" cellspacing="0"><tr>{scale}</tr></table></td></tr>
<tr><td class="pad" style="padding:28px 36px 8px"><table role="presentation" cellpadding="0" cellspacing="0"><tr><td style="vertical-align:middle"><img src="../app/alignsynch-icon.png" width="28" height="28" alt="" style="display:block;border:0"></td><td style="vertical-align:middle;padding-left:8px;font:700 18px Inter,Arial,sans-serif;color:{C["primary"]}">Align<span style="font-weight:400;color:{C["muted"]}">Synch</span></td></tr></table></td></tr>
<tr><td class="pad" style="padding:12px 36px 28px">
<p style="margin:0 0 6px;font:600 12px Inter,Arial,sans-serif;letter-spacing:.08em;text-transform:uppercase;color:{C["deep"]}">{R(e["kicker"])}</p>
<h1 style="margin:0 0 16px;font:700 24px/1.25 Inter,Arial,sans-serif;color:{C["primary"]}">{R(e["heading"])}</h1>
{body}{facts}{nt}{btn}{sec}
</td></tr>
<tr><td class="pad" style="padding:18px 36px;background:{C["paper"]};border-top:1px solid {C["border"]};font-size:12px;line-height:1.5;color:{C["muted"]}">{foot}<br><a href="#" style="color:{C["deep"]}">Email Settings</a> · <a href="#" style="color:{C["deep"]}">Privacy Center</a> · <a href="#" style="color:{C["deep"]}">Help</a></td></tr>
</table></td></tr></table></body></html>
'''
def write(out):
    os.makedirs(out + '/emails', exist_ok=True)
    ids = [e['id'] for e in EMAILS]; assert len(ids) == len(set(ids))
    json.dump({'version': '2.2.0', 'description': 'Lifecycle email registry. Tokens stay unresolved here; emails/<id>.html are rendered samples.', 'emails': EMAILS}, open(out + '/emails/emails.json', 'w'), ensure_ascii=False, indent=1)
    for e in EMAILS: open(f'{out}/emails/{e["id"]}.html', 'w').write(render(e))
    return EMAILS
