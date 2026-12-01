"""config/settings.json: every product setting, decision and placeholder, with scope, owner, status and citation. 2.3.0."""
import json, os
V = '2.3.0'
SCOPES = [
 {'id': 'system', 'label': 'System', 'who': 'Admin Only', 'editable_by': 'PM (Hermes) in Admin Settings', 'desc': 'Product rules and lifecycle timings. Same for every member. Changing one is a config bump, not a spec rewrite.'},
 {'id': 'account', 'label': 'Account', 'who': 'The Paying Initiator', 'editable_by': 'Initiator', 'desc': 'Plan, billing and account-wide defaults. Never shown to a Counterparty.'},
 {'id': 'user', 'label': 'User', 'who': 'Each Person', 'editable_by': 'Each Person (Initiator or Counterparty)', 'desc': 'Personal preferences: notifications, privacy, consent, theme and language.'},
 {'id': 'relationship', 'label': 'Relationship', 'who': 'Both People in One Relationship', 'editable_by': 'Both People (One Proposes, the Other Accepts)', 'desc': 'Per-relationship choices that both people see and agree to.'},
]
STATUSES = {'proposed': {'icon': '◌', 'word': 'Proposed', 'means': 'A recommended value. Shown in the prototype. Needs sign-off (Hermes for PM settings; Jaden and Walt for UX settings).'},
            'approved': {'icon': '✓', 'word': 'Approved', 'means': 'Signed off by the owner and both reviewers. Doc follow-ups open until closed.'},
            'locked': {'icon': '🔒', 'word': 'Locked', 'means': 'A product rule. Changing it is a product decision (Hermes), not a setting change.'}}
VAL = 'VALIDATION.md · PM Decisions (Open)'
def S(key, label, scope, type, value, *, default=None, range=None, enum=None, unit='', status='proposed', owner='pm', editable_by=None, rationale='', cite=(), ref=None,
      earlier=None, changed=False, token=None, display=None, screens=(), flows=(), group=''):
    d = dict(key=key, label=label, scope=scope, group=group, type=type, value=value, default=value if default is None else default)
    if range: d['range'] = range
    if enum: d['enum'] = enum
    if unit: d['unit'] = unit
    if display is not None: d['display'] = display
    if token: d['token'] = token
    d.update(status=status, owner=owner, editable_by=editable_by or {s['id']: s['editable_by'] for s in SCOPES}[scope], rationale=rationale, citations=list(cite))
    if ref: d['decision_ref'] = ref
    if earlier is not None: d['earlier'] = earlier
    d['changed_in_2_3'] = changed
    d['screens'] = list(screens); d['flows'] = list(flows)
    return d

SETTINGS = [
 # ---------------- System: product rules (Locked) ----------------
 S('plan.name', 'Plan Name', 'system', 'string', 'Basic', status='locked', group='Plan and Trial', rationale='One plan (PM 2026-11-19, #1241).', cite=['Launch Desk #1241'], token='plan.name', screens=['pub-pricing', 'pay-billing', 'bill-trial']),
 S('plan.price', 'Plan Price', 'system', 'money', '$9.99', unit='per relationship, per month', status='locked', group='Plan and Trial', rationale='One plan at $9.99 a month, covering one relationship.', cite=['Launch Desk #1241', '#1161'], token='plan.price', screens=['pub-pricing', 'bill-trial']),
 S('plan.covers', 'Relationships per Plan', 'system', 'number', 1, status='locked', group='Plan and Trial', rationale='Capacity note "1 Relationship".', cite=['#1161'], screens=['pub-pricing']),
 S('trial.days', 'Free Trial Length', 'system', 'number', 7, unit='days', status='locked', group='Plan and Trial', rationale='The 7 days start when the Counterparty accepts, never at sign-up.', cite=['#1261', 'flows/trial-and-extra-week.json'], token='trial.days', flows=['trial-and-extra-week'], screens=['rd-trial-payment', 'bill-trial']),
 S('trial.starts_on', 'Trial Starts On', 'system', 'enum', 'counterparty-accepts', enum=['counterparty-accepts'], status='locked', group='Plan and Trial', rationale='Product rule. Public CTA reads "Start Free" for this reason.', cite=['CPO decision 2026-11-29'], screens=['pub-pricing', 'wiz-s5']),
 S('extra_week.days', 'Extra Week Length', 'system', 'number', 7, unit='days', status='locked', group='Plan and Trial', token='extra_week.days', rationale='One free Extra Week after a trial ends without a card.', cite=['flows/trial-and-extra-week.json'], flows=['trial-and-extra-week'], screens=['rd-extra-week', 'bill-extra']),
 S('extra_week.count', 'Extra Weeks per Relationship', 'system', 'number', 1, status='locked', group='Plan and Trial', token='extra_week.count', rationale='One per relationship, only after the free trial.', cite=['flows/trial-and-extra-week.json']),
 S('stage.count', 'Number of Stages', 'system', 'number', 6, status='locked', group='Stages', rationale='Six stages; Stages 1–5 are Set Up, Stage 6 is Align.', cite=['project-spec reference/stages']),
 S('stage.6', 'Stage 6 Name', 'system', 'string', 'Align', status='locked', group='Stages', token='stage.6', rationale='Always "Stage 6 · Align".', cite=['project-spec reference/stages/stage-6-align']),
 S('billing.visible_to_counterparty', 'Counterparty Sees Billing', 'system', 'boolean', False, status='locked', group='Privacy Rules', rationale='The Counterparty never sees price, plan, trial, card or billing. A billing URL lands on a neutral page.', cite=['CPO decision 2026-11-30 (Counterparty billing guard)'], screens=['bill-c-guard', 'pay-c', 'rd-trial-ended-c']),
 S('answers.reveal', 'When Answers Are Revealed', 'system', 'enum', 'both-finish', enum=['both-finish'], status='locked', group='Privacy Rules', rationale='Sealed answers: nobody sees anyone\'s answers until both people finish.', cite=['v22/sealed-answers.html'], screens=['prv-sealed', 'prv-sealed-c']),
 S('ui.problem_tone', 'Tone for Problems', 'system', 'enum', 'amber', enum=['amber'], status='locked', owner='cpo', group='Design Rules', rationale='No red anywhere: apricot-to-sage scale, status as icon plus word.', cite=['Design Spec v2.0'], screens=['bill-failed', 'auth-sign-in-error']),
 # ---------------- System: the 11 PM questions (Proposed) ----------------
 S('invite.expiry_days', 'Invite Link Expiry', 'system', 'number', 14, range=[3, 30], unit='days', group='Invites', token='invite.expiry_days', ref='PM-3', earlier=14,
   rationale='14 days fits a sensitive, non-urgent invite (the trial clock does not run until accept, so a longer window costs nothing). One reminder 2 days before expiry. Resend issues a fresh link and restarts the clock; Cancel kills the old link at once.',
   cite=[VAL + ' #3', 'flows/counterparty-invite-and-join.json', 'em-invitation-reminder'], flows=['counterparty-invite-and-join'], screens=['err-invite-expired', 'rd-invited-members', 'em-invite-expired']),
 S('invite.reminder_before_days', 'Invite Reminder', 'system', 'number', 2, range=[1, 7], unit='days before expiry', group='Invites', ref='PM-3', rationale='One reminder only. More would pressure someone who may be weighing a hard conversation.', cite=['em-invitation-reminder']),
 S('invite.auto_send_on_verify', 'Send the Held Invite When Email Is Confirmed', 'system', 'boolean', True, group='Invites', ref='PM-8', earlier='undecided (held, wait for a second press)',
   rationale='The Initiator already pressed Send Invite; confirming the email is a gate, not a second decision. Auto-send removes a step that the onboarding eval flagged (about 8 screens before the first invite). The Verified page says "Your Invite to Elena Is on Its Way" with Cancel Invite until she opens it.',
   cite=[VAL + ' #8', 'ONBOARDING-EVAL.md · Overall'], flows=['sign-up-and-verify', 'counterparty-invite-and-join'], screens=['auth-verify', 'auth-verified', 'onb-assist-s5']),
 S('retention.deletion_grace_days', 'Account Deletion Grace Period', 'system', 'number', 30, range=[7, 30], unit='days', group='Data and Deletion', token='retention.deletion_grace_days', ref='PM-4', earlier=30,
   rationale='30 days matches what members expect from large consumer apps and gives time to undo. Reminder 3 days before. Restore is one click from the email or by signing in.',
   cite=[VAL + ' #4', 'flows/account-deletion.json', 'GDPR Art. 17 (erasure without undue delay; a short, disclosed grace window is common practice)'], flows=['account-deletion'], screens=['set2-delete', 'acct-deletion-scheduled', 'em-deletion-scheduled']),
 S('retention.shared_during_grace', 'Shared Answers While Deletion Is Pending', 'system', 'enum', 'normal-until-date', enum=['normal-until-date', 'frozen-read-only', 'removed-immediately'], group='Data and Deletion', ref='PM-4', earlier='normal until the date (2.2.0 copy)',
   rationale='Everything works as normal during the grace period, and the other person is not told: cancelling stays clean and nothing signals intent early. On the deletion date the relationships close for both people, the leaving person\'s unfinished (sealed) answers are deleted at once, and the other person gets the Relationship Closed email.',
   cite=[VAL + ' #4', 'em-relationship-closed-counterparty', 'Sealed answers rule'], flows=['account-deletion'], screens=['set2-delete', 'acct-deletion-scheduled', 'acct-deletion-scheduled-c']),
 S('retention.shared_results_after_close_days', 'Other Person Keeps Finished Results For', 'system', 'number', 30, range=[0, 90], unit='days after the deletion date', group='Data and Deletion', ref='PM-4', earlier=30,
   rationale='Results you both finished are a shared record. The other person can read and download them for 30 days after the relationship closes, then they are removed. Their own answers stay theirs.',
   cite=[VAL + ' #4', 'set2-delete'], flows=['account-deletion'], screens=['set2-delete', 'acct-deletion-scheduled']),
 S('retention.export_link_days', 'Data Export Link Lifetime', 'system', 'number', 7, range=[1, 14], unit='days', group='Data and Deletion', token='retention.export_link_days', ref='PM-5', earlier=7,
   rationale='7 days, and the download needs the person to be signed in, so a forwarded email link is useless to anyone else. Single file, one relationship\'s sealed answers only after both finished.',
   cite=[VAL + ' #5', 'flows/data-export.json', 'GDPR Art. 20 (portability)'], flows=['data-export'], screens=['set2-data', 'set2-export-ready', 'em-export-ready']),
 S('retention.export_requires_sign_in', 'Export Download Needs Sign-In', 'system', 'boolean', True, group='Data and Deletion', ref='PM-5', earlier='not specified', changed=True,
   rationale='New in 2.3.0. Relationship answers are sensitive; a bare emailed link is the weakest point of an export.', cite=['flows/data-export.json']),
 S('billing.dunning_mode', 'Failed Payment Retries', 'system', 'enum', 'smart', enum=['smart', 'fixed'], group='Billing', ref='PM-6', earlier='fixed (days 2 and 5)', changed=True,
   rationale='Use the payment provider\'s smart retries (Stripe default: up to 8 tries within 2 weeks) instead of two fixed retries. Recovers more involuntary churn on a $9.99 plan, at no extra cost.',
   cite=[VAL + ' #6', 'https://docs.stripe.com/billing/revenue-recovery/smart-retries'], flows=['failed-payment-dunning'], screens=['bill-failed', 'bill-final', 'em-payment-failed', 'em-payment-final']),
 S('billing.dunning_window_days', 'Retry Window', 'system', 'number', 14, range=[7, 21], unit='days', group='Billing', ref='PM-6', earlier=7, changed=True, token='billing.dunning_pause_day', display=14,
   rationale='Stage 6 pauses on day 14 if the card still fails (was day 7). Nothing is deleted; adding a card resumes at once.', cite=['https://docs.stripe.com/billing/revenue-recovery/smart-retries'], flows=['failed-payment-dunning'], screens=['bill-failed', 'bill-final']),
 S('billing.dunning_retry_copy', 'Retry Wording', 'system', 'string', 'over the next 2 weeks', group='Billing', ref='PM-6', earlier='2 and 5', changed=True, token='billing.dunning_retry_days', display='over the next 2 weeks',
   rationale='Smart retries have no fixed days, so the copy names the window, not the days.', cite=['em-payment-failed']),
 S('billing.dunning_final_notice_day', 'Final Notice Day', 'system', 'number', 10, range=[5, 14], unit='days after the failed charge', group='Billing', ref='PM-6', earlier='day 5', changed=True,
   rationale='Final notice 4 days before the pause.', cite=['em-payment-final'], screens=['bill-final']),
 S('winback.offer', 'Win-Back Offer', 'system', 'enum', 'none', enum=['none', 'extra-week', 'discount'], group='Billing', ref='PM-7', earlier='none',
   rationale='One email after cancel, no discount, no countdown. Discounts train members to cancel for a better price and clash with a single, honest $9.99 plan.', cite=[VAL + ' #7', 'CPO decision 2026-11-30 (win-back)'], flows=['cancel-and-win-back'], screens=['bill-winback', 'em-win-back']),
 S('winback.emails', 'Win-Back Emails', 'system', 'number', 1, range=[0, 2], group='Billing', ref='PM-7', earlier=1, rationale='One message, sent 7 days after cancel.', cite=['em-win-back']),
 S('extra_week.after_paid_lapse', 'Extra Week After a Paid Plan Lapses', 'system', 'boolean', False, group='Billing', ref='PM-7', earlier='undecided',
   rationale='The Extra Week is a one-time trial courtesy. After a paid plan lapses, dunning already gives 14 days, and reactivation keeps every answer.', cite=[VAL + ' #7', 'flows/trial-and-extra-week.json']),
 S('roles.custom', 'Custom Roles and Permissions', 'system', 'boolean', False, group='Roles', ref='PM-9', earlier='undecided',
   rationale='Out of scope for v2: a relationship is two people by design. Role labels (Brother, Sister, Co-Founder) stay renamable per relationship; permissions do not change.', cite=[VAL + ' #9'], screens=['wiz-s2', 'rd-live-members-i']),
 S('notify.channels', 'Notification Channels', 'system', 'enum', 'email+in-app', enum=['email+in-app', 'email+in-app+push', 'email+in-app+push+sms'], group='Notifications', ref='PM-10', earlier='email only (mockup)',
   rationale='Email plus in-app for launch. Web push is a 2.4+ candidate. SMS stays out: relationship content on a lock screen is a privacy risk, and SMS adds cost and phone numbers we don\'t want to hold.', cite=[VAL + ' #10'], screens=['set2-notifications', 'notif']),
 S('trust.publish_rule', 'Trust Page Claims', 'system', 'enum', 'verified-only', enum=['verified-only', 'all-drafted'], group='Trust', ref='PM-11', earlier='all drafted claims shown',  changed=True,
   rationale='Publish only claims engineering has verified. In 2.3.0 each claim carries a status; Pending claims (encryption at rest, staff access logged) are hidden from members and shown to reviewers only.', cite=[VAL + ' #11'], screens=['pub-trust', 'prv-center']),
 S('support.access_grant', 'Support Access to an Account', 'system', 'enum', 'not-offered', enum=['not-offered', 'member-granted-72h'], group='Trust', ref='PM-12', earlier='setting shown in Privacy (build it?)', changed=True,
   rationale='Drop for launch. "Nobody else sees your answers" is the brand promise; a support-access switch weakens it for little gain at launch volume. Support works from account metadata and the member\'s own screen. Revisit with a time-boxed, member-granted option that never includes sealed answers.', cite=[VAL + ' #12'], screens=['set2-privacy', 'sup-contact']),
 S('templates.my_templates_in_basic', 'My Templates in Basic', 'system', 'boolean', True, group='Templates', ref='PM-1', earlier='shown to every Initiator',
   rationale='One plan means every feature is in Basic. My Templates was a Family feature; Family is gone.', cite=[VAL + ' #1', '#1237'], screens=['tpl-mine', 'tpl-mt-detail']),
 S('templates.delete_policy', 'Delete or Archive a My Template', 'system', 'enum', 'delete-unused-archive-used', enum=['delete-unused-archive-used', 'archive-only'], group='Templates', ref='PM-2', earlier='delete unused, archive in use (prototype); archive-only (app code)',
   rationale='Unused templates can be deleted (nothing points at them); a template in use can only be archived so live relationships keep their Aspects. The app code (archive-only) should follow the prototype.', cite=[VAL + ' #2', 'lib/member/card-menu.ts:28 (11-29 audit)'], screens=['tpl-mt-detail', 'tpl-mt-detail-unused']),
 S('auth.signin_errors', 'Sign-In Error Wording', 'system', 'enum', 'neutral', enum=['neutral'], status='proposed', owner='cpo', group='Security', rationale='"That Didn\'t Match", never "no account with that email" (no account enumeration).', cite=['CPO decision 2026-11-30'], screens=['auth-sign-in-error']),
 S('auth.session_days', 'Stay Signed In', 'system', 'number', 30, range=[1, 90], unit='days', owner='cpo', group='Security', rationale='Placeholder. Sessions and devices are listed in Sign-In and Security, with Sign Out Everywhere.', cite=['set2-security'], screens=['set2-security', 'auth-session-expired']),
 # ---------------- Account (Initiator) ----------------
 S('account.plan', 'Plan', 'account', 'string', 'Basic', status='locked', group='Plan', rationale='One plan; nothing to choose.', cite=['#1241'], screens=['pay-billing']),
 S('account.receipt_email', 'Send Receipts By Email', 'account', 'boolean', True, owner='cpo', group='Billing', rationale='Receipts go to the account email; the invitee is never charged or emailed about money.', cite=['em-receipt'], screens=['pay-billing', 'em-receipt']),
 S('account.name_pattern', 'Relationship Name Pattern', 'account', 'string', '{{goal}}', owner='cpo', group='Defaults', rationale='Dashboard note "Names follow your Name Pattern." Default uses the shared goal as the name.', cite=['dash-i'], screens=['dash-i', 'wiz-s1']),
 S('account.default_template', 'Default Template for New Relationships', 'account', 'string', 'none', owner='cpo', group='Defaults', rationale='No default; the catalog or a My Template is picked each time.', cite=['tpl-mine'], screens=['tpl-mine', 'onb-modal']),
 # ---------------- User (each person) ----------------
 S('user.notify.digest', 'Email Digest', 'user', 'enum', 'instant', enum=['instant', 'daily', 'weekly'], owner='cpo', group='Notifications', rationale='Instant by default for relationship events; members can switch to a daily or weekly digest.', cite=['CPO decision 2026-11-30 (notifications)'], screens=['set2-notifications', 'set2-notifications-c']),
 S('user.notify.quiet_hours', 'Quiet Hours', 'user', 'string', 'off', default='off (suggested 22:00–07:00 when turned on)', owner='cpo', group='Notifications', rationale='Offered, off by default.', cite=['CPO decision 2026-11-30 (notifications)'], screens=['set2-notifications']),
 S('user.notify.security_and_payment', 'Security and Payment Notices', 'user', 'boolean', True, status='locked', owner='cpo', group='Notifications', rationale='Always on. Payment notices go to the Initiator only.', cite=['CPO decision 2026-11-30 (notifications)'], screens=['set2-notifications']),
 S('user.privacy.hide_last_seen', 'Hide My Last-Seen Time', 'user', 'boolean', True, owner='cpo', group='Privacy', rationale='On by default; the other person sees "Active Recently" at most when it is off.', cite=['CPO decision 2026-11-30 (last-seen)'], screens=['set2-privacy', 'set2-privacy-c']),
 S('user.consent.product_news', 'Product News Emails', 'user', 'boolean', False, owner='cpo', group='Consent', rationale='Optional consents start off (opt-in).', cite=['CPO decision 2026-11-30 (consent)', 'GDPR Art. 7'], screens=['auth-sign-up', 'prv-consent', 'set2-privacy']),
 S('user.consent.usage_counts', 'Anonymous Usage Counts', 'user', 'boolean', False, owner='cpo', group='Consent', rationale='Off by default. Counts only, never answers.', cite=['CPO decision 2026-11-30 (consent)'], screens=['prv-consent', 'set2-privacy']),
 S('user.theme', 'Theme', 'user', 'enum', 'system', enum=['system', 'light', 'dark'], owner='cpo', group='Preferences', rationale='Follow the device.', cite=['set2-prefs'], screens=['set2-prefs']),
 S('user.language', 'Language', 'user', 'enum', 'en', enum=['en'], owner='cpo', group='Preferences', rationale='English at launch; the token registry is ready for more.', cite=['tokens/user.json'], screens=['set2-prefs']),
 # ---------------- Relationship (both people) ----------------
 S('rel.role_labels', 'Role Labels', 'relationship', 'string', '{{initiator_label}} / {{counterparty_label}}', default='From the template (for example Brother / Sister)', owner='cpo', group='Identity', rationale='Rename-only, set at Stage 2 and editable later; the other person sees the change. Not permissions (see Custom Roles).', cite=['wiz-s2', 'PM-9'], screens=['wiz-s2', 'rd-live-members-i']),
 S('rel.reminder_rhythm', 'Answer Reminders', 'relationship', 'enum', 'weekly', enum=['off', 'weekly', 'every-2-weeks'], owner='cpo', group='Rhythm', rationale='A gentle weekly nudge while either person has unanswered Aspects. Either person can turn reminders down for themselves.', cite=['dash-admin'], screens=['dash-admin']),
 S('rel.chat', 'Relationship Chat', 'relationship', 'boolean', True, owner='cpo', group='Conversation', rationale='On; read-only while paused.', cite=['chat-rel-paused'], screens=['chat-rel', 'chat-rel-paused']),
 S('rel.aspect_changes', 'Changing Aspects After Invite', 'relationship', 'enum', 'propose-and-accept', enum=['propose-and-accept'], status='locked', owner='cpo', group='Conversation', rationale='One person proposes, the other accepts or declines; changes apply from the next round.', cite=['rd-live-aspects-i', 'rd-live-aspects-c'], screens=['rd-live-aspects-i', 'rd-live-aspects-c']),
 S('rel.pause_by', 'Who Can Pause the Relationship', 'relationship', 'enum', 'initiator', enum=['initiator', 'either-person'], owner='cpo', group='Rhythm', rationale='The Initiator owns the relationship (and its plan); the Counterparty can always Leave.', cite=['dash-admin', 'rd-live-members-c'], screens=['dash-admin', 'rd-live-members-c']),
]

TRUST_CLAIMS = [
 {'claim': 'Answers stay sealed until you both finish.', 'status': 'verified', 'basis': 'Product rule (by design)'},
 {'claim': 'We never sell your data or show ads.', 'status': 'verified', 'basis': 'Business model (one paid plan)'},
 {'claim': 'Data is encrypted in transit (TLS).', 'status': 'verified', 'basis': 'Hosting default (HTTPS only)'},
 {'claim': 'Data is encrypted at rest.', 'status': 'pending', 'basis': 'Needs engineering confirmation of the database and backups'},
 {'claim': 'Staff access is logged.', 'status': 'pending', 'basis': 'Needs an access log to exist before launch'},
 {'claim': 'Download or delete your data any time.', 'status': 'verified', 'basis': 'Settings › Your Data'},
]

SCHEMA = {'$schema': 'https://json-schema.org/draft/2020-12/schema', '$id': 'config/settings.schema.json', 'title': 'AlignSynch Scoped Settings', 'type': 'object', 'required': ['version', 'scopes', 'settings'],
  'properties': {'version': {'type': 'string'}, 'settings': {'type': 'array', 'items': {'type': 'object', 'required': ['key', 'label', 'scope', 'type', 'value', 'default', 'status', 'editable_by', 'rationale', 'citations'],
    'properties': {'key': {'type': 'string', 'pattern': '^[a-z0-9_.]+$'}, 'scope': {'enum': ['system', 'account', 'user', 'relationship']}, 'type': {'enum': ['string', 'number', 'boolean', 'enum', 'money']},
      'status': {'enum': ['proposed', 'approved', 'locked']}, 'owner': {'enum': ['pm', 'cpo']}, 'range': {'type': 'array', 'minItems': 2, 'maxItems': 2}, 'enum': {'type': 'array'},
      'token': {'type': 'string', 'description': 'Token key this setting governs (kit.js overlays the value at runtime).'}, 'display': {'description': 'Value shown in copy when it differs from the raw value.'},
      'decision_ref': {'type': 'string', 'description': 'PM-n from VALIDATION.md (the 11 Hermes questions).'}, 'earlier': {'description': 'Value or state in 2.2.0.'}, 'changed_in_2_3': {'type': 'boolean'},
      'screens': {'type': 'array', 'items': {'type': 'string'}}, 'flows': {'type': 'array', 'items': {'type': 'string'}}}}}}}

def write(out):
    keys = [s['key'] for s in SETTINGS]; assert len(keys) == len(set(keys)), 'dup setting key'
    doc = {'version': V, 'updated': '2026-11-30', 'description': 'Every product setting, decision and placeholder, by scope. Values marked Proposed are shown in the prototype and wait for sign-off: Hermes for PM settings, Jaden and Walt for UX settings. Reviewers approve or propose changes in Studio › Settings; the review export carries them. Changing a value is a config bump (edit this file), not a spec rewrite.',
           'scopes': SCOPES, 'statuses': STATUSES, 'trust_claims': TRUST_CLAIMS, 'settings': SETTINGS}
    json.dump(doc, open(out + '/config/settings.json', 'w'), ensure_ascii=False, indent=1)
    json.dump(SCHEMA, open(out + '/config/settings.schema.json', 'w'), ensure_ascii=False, indent=1)
    return len(SETTINGS)
