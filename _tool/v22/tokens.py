"""Token registry for the v2.2 mockup. Writes tokens/*.json. Levels: global (product constants, enums, lexicons, micro-copy),
system (runtime variables; values here are the prototype's sample data), user (a member's own defaults and preferences).
Resolution: user override (localStorage) > user.json > system.json > global.json. Patterns may reference other tokens."""
import json, os
V = '2.3.0'
def T(key, type, value, desc, scope, owner='cpo', locked=False, example=None, decision=None, **kw):
    d = dict(key=key, type=type, value=value, description=desc, scope=scope, owner=owner)
    if locked: d['locked'] = True
    if example: d['example'] = example
    if decision: d['decision'] = decision
    d.update(kw); return d
S_ALL = ['templates', 'relationships', 'sessions', 'aspects', 'opinions', 'assessments', 'gap-analysis', 'micro-copy', 'entity-display', 'emails']

GLOBAL = [
 # product and plan (PM-owned, locked in the editor)
 T('product.name', 'constant', 'AlignSynch', 'Product name in UI, emails and page titles.', ['micro-copy', 'emails', 'entity-display'], 'pm', True),
 T('plan.name', 'constant', 'Basic', 'The one plan (PM decision 2026-11-19, #1241).', ['micro-copy', 'emails'], 'pm', True),
 T('plan.price', 'money', '$9.99', 'Price of Basic, per relationship, per period.', ['micro-copy', 'emails'], 'pm', True),
 T('plan.period', 'constant', 'month', 'Billing period word.', ['micro-copy', 'emails'], 'pm', True),
 T('plan.covers', 'constant', '1 Relationship', 'Capacity note (#1161).', ['micro-copy'], 'pm', True),
 T('trial.days', 'number', 7, 'Free days per relationship. The clock starts when the Counterparty accepts.', ['relationships', 'micro-copy', 'emails'], 'pm', True),
 T('extra_week.days', 'number', 7, 'Length of the one free Extra Week after a trial ends without a card.', ['relationships', 'micro-copy', 'emails'], 'pm', True),
 T('extra_week.count', 'number', 1, 'How many Extra Weeks a relationship can take.', ['relationships'], 'pm', True),
 T('invite.expiry_days', 'number', 14, 'Days before an unanswered invite link expires. A reminder goes 2 days before.', ['relationships', 'emails'], 'pm', decision='pm-open'),
 T('retention.deletion_grace_days', 'number', 30, 'Days between asking to delete an account and the deletion running. Cancel any time before.', ['micro-copy', 'emails'], 'pm', decision='pm-open'),
 T('retention.export_link_days', 'number', 7, 'Days a data export download link stays valid.', ['micro-copy', 'emails'], 'pm', decision='pm-open'),
 T('billing.dunning_retry_days', 'constant', 'over the next 2 weeks', 'When the card is retried after a failed charge (smart retries; governed by config/settings.json billing.dunning_retry_copy).', ['emails', 'micro-copy'], 'pm', decision='pm-open'),
 T('billing.dunning_pause_day', 'number', 14, 'Day after a failed charge when Stage 6 pauses if the card still fails. Nothing is deleted.', ['emails', 'micro-copy'], 'pm', decision='pm-open'),
 # stages and states
 T('stage.names', 'enum', [{'id': 1, 'label': 'Details'}, {'id': 2, 'label': 'Settings'}, {'id': 3, 'label': 'Aspects'}, {'id': 4, 'label': 'Account'}, {'id': 5, 'label': 'Invite'}, {'id': 6, 'label': 'Align'}], 'The six stages. Stages 1–5 are Set Up; Stage 6 is Align.', ['relationships', 'micro-copy'], 'pm', True),
 T('stage.6', 'constant', 'Align', 'Stage 6 name. Always "Stage 6 · Align" or "Stage 6", never "Align is paused".', ['micro-copy', 'emails'], 'pm', True),
 T('enum.relationship_state', 'enum', [
   {'id': 'draft', 'label': 'Draft', 'icon': '✎', 'tone': 'neutral'}, {'id': 'invited', 'label': 'Invite Sent', 'icon': '✉', 'tone': 'status'},
   {'id': 'joined', 'label': 'Joined', 'icon': '✓', 'tone': 'status'}, {'id': 'waiting', 'label': 'Waiting on Answers', 'icon': '◷', 'tone': 'status'},
   {'id': 'live', 'label': 'Live', 'icon': '●', 'tone': 'synch'}, {'id': 'trial', 'label': 'Free Trial', 'icon': '◷', 'tone': 'billing', 'initiator_only': True},
   {'id': 'extra_week', 'label': 'Extra Week', 'icon': '◷', 'tone': 'billing', 'initiator_only': True}, {'id': 'paused', 'label': 'Paused', 'icon': '⏸', 'tone': 'small-gap'},
   {'id': 'closed', 'label': 'Closed', 'icon': '■', 'tone': 'neutral'}], 'Relationship states with their status word and icon. Billing states are never shown to the Counterparty; they see Live or Paused.', ['relationships', 'entity-display'], 'cpo'),
 T('enum.gap_status', 'enum', [{'id': 'synch', 'label': 'In Synch', 'icon': '✓', 'tone': 'synch'}, {'id': 'small', 'label': 'Small Gap', 'icon': '◐', 'tone': 'small-gap'}, {'id': 'gap', 'label': 'Gap', 'icon': '◆', 'tone': 'gap'}], 'Gap analysis results per Aspect.', ['gap-analysis', 'entity-display', 'emails'], 'cpo'),
 T('enum.alignment_tolerance', 'enum', [{'id': 'strict', 'label': 'Strict', 'hint': 'Same number counts as In Synch'}, {'id': 'standard', 'label': 'Standard', 'hint': 'Within 1 counts as In Synch'}, {'id': 'relaxed', 'label': 'Relaxed', 'hint': 'Within 2 counts as a Small Gap'}], 'Alignment Tolerance (the one name everywhere; Stage 2 still says "Setting" on main).', ['templates', 'gap-analysis'], 'cpo'),
 T('enum.mode', 'enum', [{'id': 'basic', 'label': 'Basic Mode', 'hint': 'Feel and Wish'}, {'id': 'advanced', 'label': 'Advanced Mode', 'hint': 'Adds Think and Guess'}], 'Opinion modes.', ['templates', 'opinions'], 'cpo'),
 T('enum.opinion_kinds', 'enum', [{'id': 'feel', 'label': 'Feel', 'hint': 'How It Is Now'}, {'id': 'wish', 'label': 'Wish', 'hint': 'How You Want It'}, {'id': 'think', 'label': 'Think', 'hint': 'Advanced Mode'}, {'id': 'guess', 'label': 'Guess', 'hint': 'Advanced Mode'}], 'The questions asked per Aspect.', ['opinions', 'assessments'], 'cpo'),
 T('enum.scale', 'enum', [1, 2, 3, 4, 5], 'Answer scale 1–5. Colour runs apricot (1) to sage (5); never red.', ['opinions'], 'cpo', True),
 T('enum.category', 'enum', [{'id': 'family', 'label': 'Family'}, {'id': 'couples', 'label': 'Couples'}, {'id': 'work', 'label': 'Work'}, {'id': 'friends', 'label': 'Friends'}, {'id': 'community', 'label': 'Community'}], 'Template categories (Library filters).', ['templates'], 'cpo'),
 T('enum.reminder_cadence', 'enum', [{'id': 'off', 'label': 'Off'}, {'id': 'gentle', 'label': 'Gentle', 'hint': 'Every 4 days'}, {'id': 'standard', 'label': 'Standard', 'hint': 'Every 2 days'}], 'How often we nudge someone who has not answered.', ['sessions', 'emails'], 'cpo'),
 # lexicons
 T('lexicon.party_labels', 'lexicon', [
   {'label': 'Brother', 'hint': 'Family'}, {'label': 'Sister', 'hint': 'Family'}, {'label': 'Sibling', 'hint': 'Family'}, {'label': 'Parent', 'hint': 'Family'}, {'label': 'Adult Child', 'hint': 'Family'},
   {'label': 'Partner', 'hint': 'Couples'}, {'label': 'Spouse', 'hint': 'Couples'}, {'label': 'Co-Parent', 'hint': 'Family'},
   {'label': 'Co-Founder', 'hint': 'Work'}, {'label': 'Business Partner', 'hint': 'Work'}, {'label': 'Manager', 'hint': 'Work'}, {'label': 'Teammate', 'hint': 'Work'},
   {'label': 'Friend', 'hint': 'Friends'}, {'label': 'Roommate', 'hint': 'Friends'}, {'label': 'Neighbour', 'hint': 'Community'}], 'Suggested party labels (type-ahead in the Template Builder and Stage 1).', ['templates', 'relationships', 'entity-display'], 'cpo'),
 T('lexicon.aspects', 'lexicon', [
   {'label': 'Contact Frequency', 'hint': 'Brother–Sister', 'question': 'How does how often you are in touch compare to what each wants?', 'low': 'Far Short', 'high': 'As Wanted'},
   {'label': 'Old Roles', 'hint': 'Brother–Sister', 'question': 'How much do old roles still decide how you treat each other?', 'low': 'Entirely', 'high': 'Not at All'},
   {'label': 'Showing Up', 'hint': 'Brother–Sister', 'question': 'When one of you needs something, how reliably does the other show up?', 'low': 'Rarely', 'high': 'Always'},
   {'label': 'Parent Decisions', 'hint': 'Brother–Sister', 'question': 'How well do you handle decisions about your parents together?', 'low': 'Avoided or Fought', 'high': 'Shared and Agreed'},
   {'label': 'Feeling Respected', 'hint': 'Brother–Sister', 'question': 'How much does each of you feel respected by the other?', 'low': 'Not Much', 'high': 'Fully'},
   {'label': 'Time Together', 'hint': 'Partners', 'question': 'How does the time you spend together compare to what each of you wants?', 'low': 'Far Short', 'high': 'As Wanted'},
   {'label': 'Money', 'hint': 'Partners', 'question': 'How well do you agree on how money is earned, saved and spent?', 'low': 'Not at All', 'high': 'Fully'},
   {'label': 'Chores', 'hint': 'Partners', 'question': 'How fair does the split of everyday jobs feel?', 'low': 'Very Uneven', 'high': 'Fair'},
   {'label': 'Decision Rights', 'hint': 'Co-Founders', 'question': 'How clear is who decides what?', 'low': 'Unclear', 'high': 'Clear and Agreed'},
   {'label': 'Pace', 'hint': 'Co-Founders', 'question': 'How well does the pace each of you works at fit the other?', 'low': 'Out of Step', 'high': 'In Step'},
   {'label': 'How We Disagree', 'hint': 'Co-Founders', 'question': 'When you disagree, how well do you work it out?', 'low': 'Badly', 'high': 'Well'},
   {'label': 'Independence', 'hint': 'Parent and Adult Child', 'question': 'How much room does each of you give the other to decide for themselves?', 'low': 'Too Little', 'high': 'Just Right'}], 'Aspect library. Picking one fills its question and its two scale ends.', ['aspects', 'templates'], 'cpo'),
 T('lexicon.name_patterns', 'lexicon', [
   {'label': '{{relationship.title}}', 'hint': 'Your own title (default)'},
   {'label': '{{initiator.first}} and {{counterparty.first}}', 'hint': 'First names'},
   {'label': '{{initiator.first}} as {{initiator.label}} and {{counterparty.first}} as {{counterparty.label}}', 'hint': 'Names and labels'},
   {'label': '{{template.name}} · {{counterparty.first}}', 'hint': 'Template and name'}], 'Ready-made Relationship Name patterns.', ['relationships', 'entity-display'], 'cpo'),
 T('lexicon.blame_words', 'lexicon', ['always', 'never', 'fault', 'lazy', 'selfish', 'should have'], 'Words the Best Practice check flags in Aspect questions (they read as blame).', ['aspects', 'templates'], 'cpo'),
 # micro-copy
 T('copy.sealed', 'pattern', 'Your answers stay hidden from each other until you have both answered.', 'Sealed-answer promise (settled copy, Counterparty Joined email).', ['micro-copy', 'emails', 'opinions'], 'cpo'),
 T('copy.sealed_short', 'pattern', 'Private until you both finish.', 'Short sealed-answer line on the Assessment.', ['micro-copy', 'assessments'], 'cpo'),
 T('copy.trial_starts', 'pattern', 'Your {{trial.days}}-day free trial starts when {{counterparty.first}} accepts.', 'Trial anchor (Initiator only).', ['micro-copy', 'emails'], 'cpo'),
 T('copy.then_price', 'pattern', 'Then {{plan.price}} a {{plan.period}}, only if you add a card.', 'After-trial line (#1261). Initiator only.', ['micro-copy'], 'cpo'),
 T('copy.never_charged', 'pattern', 'The person you invite is never charged.', 'Initiator-facing reassurance.', ['micro-copy'], 'cpo'),
 T('copy.nothing_lost', 'pattern', 'Nothing was deleted. Everything you both answered is saved.', 'Pause reassurance.', ['micro-copy', 'emails'], 'cpo'),
 T('copy.no_sell', 'pattern', 'We never sell your data or show it to advertisers.', 'Trust line, site-wide.', ['micro-copy', 'emails'], 'cpo'),
 T('copy.come_back', 'pattern', 'To come back, use the link in your invitation email.', 'Counterparty return line (#1354).', ['micro-copy'], 'cpo'),
 T('copy.aspect_locked_help', 'pattern', 'This name comes from the template and can’t be changed here.', 'Aspect title help line (#1426).', ['micro-copy', 'aspects'], 'cpo'),
 T('copy.template_not_found', 'pattern', 'We couldn’t find that template.', 'Template-not-found heading copy (#1261).', ['micro-copy', 'templates'], 'cpo'),
 T('display.relationship_name', 'pattern', '{{relationship.title}}', 'How a relationship is named on cards, lists and emails. Pick a pattern from lexicon.name_patterns or type your own.', ['entity-display', 'relationships', 'emails'], 'cpo', example='{{initiator.first}} as {{initiator.label}} and {{counterparty.first}} as {{counterparty.label}}'),
 T('display.with_line', 'pattern', 'With {{counterparty.first}} · {{template.name}}', 'Second line on a relationship card.', ['entity-display'], 'cpo'),
 T('display.person', 'pattern', '{{first}} {{last|initials}}.', 'How another member is shown to people outside a relationship (first name and initial).', ['entity-display'], 'cpo'),
 T('email.from_name', 'constant', 'AlignSynch', 'Sender name on every email.', ['emails'], 'cpo'),
 T('email.footer', 'pattern', 'You get this because you have an AlignSynch account. {{copy.no_sell}}', 'Footer line on every email.', ['emails'], 'cpo'),
 T('support.url', 'constant', 'alignsynch.com/support', 'Where help links go.', ['emails', 'micro-copy'], 'cpo'),
]
SYSTEM = [
 T('initiator.first', 'variable', 'Marcus', 'First name of the person who set up the relationship.', ['relationships', 'emails', 'entity-display'], 'system'),
 T('initiator.last', 'variable', 'Reyes', 'Last name of the Initiator.', ['entity-display'], 'system'),
 T('initiator.email', 'variable', 'marcus.reyes@example.com', 'Initiator sign-in email.', ['emails'], 'system'),
 T('initiator.label', 'variable', 'Brother', 'The Initiator’s party label in this relationship.', ['relationships', 'entity-display'], 'system'),
 T('counterparty.first', 'variable', 'Elena', 'First name of the invited person.', ['relationships', 'emails', 'entity-display'], 'system'),
 T('counterparty.last', 'variable', 'Reyes', 'Last name of the Counterparty.', ['entity-display'], 'system'),
 T('counterparty.email', 'variable', 'elena.reyes@example.com', 'Where the invite went.', ['emails'], 'system'),
 T('counterparty.label', 'variable', 'Sister', 'The Counterparty’s party label.', ['relationships', 'entity-display'], 'system'),
 T('relationship.title', 'variable', 'Staying Close Through Busy Seasons', 'Title typed at Stage 1.', ['relationships', 'entity-display', 'emails'], 'system'),
 T('template.name', 'variable', 'Brother–Sister', 'Template the relationship came from.', ['templates', 'emails'], 'system'),
 T('template.aspect_count', 'variable', 5, 'Number of Aspects.', ['templates', 'aspects'], 'system'),
 T('session.round', 'variable', 'Round 1', 'Current assessment round.', ['sessions', 'assessments'], 'system'),
 T('gap.widest', 'variable', 'Parent Decisions', 'Aspect with the widest Gap (the Next Step).', ['gap-analysis', 'emails'], 'system'),
 T('gap.summary', 'variable', '1 In Synch · 2 Small Gap · 2 Gap', 'Result summary line.', ['gap-analysis', 'emails'], 'system'),
 T('invite.url', 'variable', 'alignsynch.com/join/k7Q2', 'Personal invite link.', ['emails'], 'system'),
 T('invite.note', 'variable', 'Hi Elena, I’d like us to try this together. No pressure, just curious where we land.', 'Personal note on the invite (#1431).', ['emails'], 'system'),
 T('invite.expires', 'variable', 'Nov 30, 2026', 'Invite expiry date.', ['emails'], 'system'),
 T('trial.end_date', 'variable', 'Nov 19, 2026', 'Trial end date (Initiator only).', ['emails'], 'system'),
 T('trial.days_left', 'variable', 3, 'Trial days left (Initiator only).', ['micro-copy'], 'system'),
 T('extra_week.end_date', 'variable', 'Nov 26, 2026', 'Extra Week end date (Initiator only).', ['emails'], 'system'),
 T('billing.card', 'variable', 'Visa ending 4242', 'Card on file (Initiator only).', ['emails'], 'system'),
 T('billing.next_date', 'variable', 'Dec 19, 2026', 'Next renewal date.', ['emails'], 'system'),
 T('billing.retry_date', 'variable', 'Dec 22, 2026', 'Next retry after a failed charge (smart retry timing).', ['emails'], 'system'),
 T('billing.pause_date', 'variable', 'Jan 2, 2027', 'Date Stage 6 pauses if the card keeps failing.', ['emails'], 'system'),
 T('billing.receipt_no', 'variable', 'AS-2026-0419', 'Receipt number.', ['emails'], 'system'),
 T('account.deletion_date', 'variable', 'Dec 16, 2026', 'When a scheduled deletion runs.', ['emails'], 'system'),
 T('export.ready_until', 'variable', 'Nov 23, 2026', 'Last day the export link works.', ['emails'], 'system'),
 T('security.device', 'variable', 'Chrome on Mac', 'Device of a new sign-in.', ['emails'], 'system'),
 T('security.place', 'variable', 'São Paulo, Brazil', 'Approximate place of a new sign-in (city level only).', ['emails'], 'system'),
 T('security.when', 'variable', 'Nov 16, 2026 at 9:41 AM', 'Time of a new sign-in.', ['emails'], 'system'),
 T('auth.code', 'variable', '482 913', 'One-time code in sign-in emails (sample).', ['emails'], 'system'),
 T('first', 'variable', 'Elena', 'Generic first name used by display.person.', ['entity-display'], 'system'),
 T('last', 'variable', 'Reyes', 'Generic last name used by display.person.', ['entity-display'], 'system'),
]
USER = [
 T('user.display_relationship_name', 'pattern', '{{display.relationship_name}}', 'Your own Relationship Name pattern. Leave as is to follow the product default.', ['entity-display'], 'user'),
 T('user.default_mode', 'enum-choice', 'basic', 'Opinion mode new templates start in.', ['templates'], 'user', enum='enum.mode'),
 T('user.default_tolerance', 'enum-choice', 'standard', 'Alignment Tolerance new templates start with.', ['templates'], 'user', enum='enum.alignment_tolerance'),
 T('user.default_reminders', 'enum-choice', 'standard', 'Reminder cadence for people you invite.', ['sessions', 'emails'], 'user', enum='enum.reminder_cadence'),
 T('user.my_label', 'variable', '', 'The label you usually use for yourself. Empty means the template decides.', ['templates', 'entity-display'], 'user'),
 T('user.invite_note', 'pattern', 'Hi {{counterparty.first}}, I’d like us to try this together.', 'Starting text for the invite note.', ['emails', 'relationships'], 'user'),
 T('user.greeting', 'pattern', 'Welcome Back, {{initiator.first}}', 'Start page greeting.', ['micro-copy'], 'user'),
 T('user.date_format', 'enum-choice', 'MMM D, YYYY', 'Date format.', ['micro-copy', 'emails'], 'user', enum=None),
 T('user.time_zone', 'variable', 'America/Sao_Paulo', 'Time zone for dates and reminders.', ['micro-copy', 'emails'], 'user'),
]
SCHEMA = {
 '$schema': 'https://json-schema.org/draft/2020-12/schema', '$id': 'tokens/registry.schema.json', 'title': 'AlignSynch Token Registry File',
 'type': 'object', 'required': ['level', 'version', 'tokens'],
 'properties': {
  'level': {'enum': ['global', 'system', 'user']}, 'version': {'type': 'string'}, 'description': {'type': 'string'},
  'tokens': {'type': 'array', 'items': {'type': 'object', 'required': ['key', 'type', 'value', 'description', 'scope', 'owner'], 'properties': {
    'key': {'type': 'string', 'pattern': '^[a-z0-9_]+(\\.[a-z0-9_]+)*$', 'description': 'Referenced in any string as {{key}} or {{key|upper|lower|title|initials}}.'},
    'type': {'enum': ['constant', 'number', 'money', 'pattern', 'enum', 'enum-choice', 'lexicon', 'variable']},
    'value': {}, 'description': {'type': 'string'},
    'scope': {'type': 'array', 'items': {'enum': S_ALL}},
    'owner': {'enum': ['pm', 'cpo', 'system', 'user'], 'description': 'pm = Hermes (product, pricing, scope); cpo = UX and copy; system = runtime value; user = member preference.'},
    'locked': {'type': 'boolean', 'description': 'Locked tokens cannot be overridden in the editor; propose a change through review instead.'},
    'decision': {'enum': ['pm-open'], 'description': 'Value is a placeholder until the PM decides.'},
    'enum': {'type': ['string', 'null'], 'description': 'For enum-choice: the enum token that lists the choices.'},
    'example': {'type': 'string'}}}}},
 'x-resolution': 'user override (localStorage as.tokens.user.v1) > user.json > system.json > global.json',
}
def write(out):
    os.makedirs(out + '/tokens', exist_ok=True)
    for lvl, rows, desc in (('global', GLOBAL, 'Product constants, enums, lexicons and micro-copy.'), ('system', SYSTEM, 'Runtime variables. Values are the prototype sample data.'), ('user', USER, 'A member’s own defaults and preferences.')):
        json.dump({'$schema': './registry.schema.json', 'level': lvl, 'version': V, 'description': desc, 'tokens': rows}, open(f'{out}/tokens/{lvl}.json', 'w'), ensure_ascii=False, indent=1)
    json.dump(SCHEMA, open(f'{out}/tokens/registry.schema.json', 'w'), ensure_ascii=False, indent=1)
    keys = [t['key'] for t in GLOBAL + SYSTEM + USER]; assert len(keys) == len(set(keys)), 'dup token'
    return len(keys)

import re
def flatmap():
    return {t['key']: t for t in GLOBAL + SYSTEM + USER}
def resolve(s, m=None, depth=0):
    m = m or flatmap()
    if depth > 6 or not isinstance(s, str): return s
    def rep(mt):
        k, f = mt.group(1), mt.group(2)
        if k not in m: return mt.group(0)
        v = m[k]['value']
        if isinstance(v, list): v = ', '.join(x['label'] if isinstance(x, dict) else str(x) for x in v)
        v = resolve(str(v), m, depth + 1)
        if f == 'upper': v = v.upper()
        elif f == 'lower': v = v.lower()
        elif f == 'initials': v = ''.join(w[0] for w in v.split())[:2].upper()
        return v
    return re.sub(r'\{\{\s*([\w.\-]+)(?:\|(\w+))?\s*\}\}', rep, s)
