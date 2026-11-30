import json, os
from tokens import GLOBAL
LEX = {t['key']: t['value'] for t in GLOBAL}
SCHEMA = {
 '$schema': 'https://json-schema.org/draft/2020-12/schema', '$id': 'schema/relationship-template.schema.json', 'title': 'Relationship Template', 'version': '2.2.0',
 'description': 'Drives the Template Builder form: each property carries x-ui hints (label, placeholder, help, widget, suggest, enumLabels). Defaults come from the token registry and the member’s saved preferences.',
 'type': 'object', 'required': ['name', 'category', 'initiator_label', 'counterparty_label', 'aspects'],
 'x-sections': [{'id': 'basics', 'title': 'Basics', 'fields': ['name', 'summary', 'category']}, {'id': 'people', 'title': 'The Two People', 'fields': ['initiator_label', 'counterparty_label', 'name_pattern']},
                {'id': 'compare', 'title': 'How Answers Compare', 'fields': ['mode', 'tolerance', 'reminders']}, {'id': 'aspects', 'title': 'Aspects', 'fields': ['aspects']}],
 'properties': {
  'name': {'type': 'string', 'minLength': 3, 'maxLength': 60, 'x-ui': {'label': 'Template Name', 'placeholder': 'e.g. Brother–Sister', 'help': 'Shown on the card and the template page. Name the relationship, not the problem.'}},
  'summary': {'type': 'string', 'maxLength': 140, 'x-ui': {'label': 'One-Line Summary', 'widget': 'textarea', 'placeholder': 'For a brother and sister who want to stay close as adults.', 'help': 'Who it’s for and what it helps with. Up to 140 characters.'}},
  'category': {'enum': [c['id'] for c in LEX['enum.category']], 'default': 'family', 'x-ui': {'label': 'Category', 'widget': 'segmented', 'enumLabels': {c['id']: c['label'] for c in LEX['enum.category']}, 'help': 'Where it appears in the Library filters.'}},
  'initiator_label': {'type': 'string', 'maxLength': 24, 'default': '{{user.my_label}}', 'x-ui': {'label': 'Person Who Sets It Up', 'placeholder': 'e.g. Brother', 'suggest': 'lexicon.party_labels', 'help': 'How questions refer to you. Comes from your saved label if you have one.'}},
  'counterparty_label': {'type': 'string', 'maxLength': 24, 'x-ui': {'label': 'Person Invited', 'placeholder': 'e.g. Sister', 'suggest': 'lexicon.party_labels', 'help': 'How questions refer to the person you invite.'}},
  'name_pattern': {'type': 'string', 'default': '{{relationship.title}}', 'x-ui': {'label': 'Default Relationship Name', 'widget': 'pattern', 'options': 'lexicon.name_patterns', 'help': 'Pre-fills the name at Stage 1. Uses tokens like {{counterparty.first}}.'}},
  'mode': {'enum': ['basic', 'advanced'], 'default': '{{user.default_mode}}', 'x-ui': {'label': 'Mode', 'widget': 'radio', 'enumLabels': {'basic': 'Basic Mode', 'advanced': 'Advanced Mode'}, 'enumHints': {'basic': 'Feel and Wish. Best for most people.', 'advanced': 'Adds Think and Guess. Takes twice as long.'}}},
  'tolerance': {'enum': ['strict', 'standard', 'relaxed'], 'default': '{{user.default_tolerance}}', 'x-ui': {'label': 'Alignment Tolerance', 'widget': 'radio', 'enumLabels': {'strict': 'Strict', 'standard': 'Standard', 'relaxed': 'Relaxed'}, 'enumHints': {t['id']: t['hint'] for t in LEX['enum.alignment_tolerance']}}},
  'reminders': {'enum': ['off', 'gentle', 'standard'], 'default': '{{user.default_reminders}}', 'x-ui': {'label': 'Reminders for the Person Invited', 'widget': 'select', 'enumLabels': {'off': 'Off', 'gentle': 'Gentle · Every 4 Days', 'standard': 'Standard · Every 2 Days'}}},
  'aspects': {'type': 'array', 'minItems': 3, 'maxItems': 8, 'x-recommended': [4, 6], 'x-ui': {'label': 'Aspects', 'suggest': 'lexicon.aspects', 'help': 'The topics you each answer. Pick from the library to fill the question and scale ends, or write your own.'},
              'items': {'type': 'object', 'required': ['title', 'question', 'low', 'high'], 'properties': {
                'title': {'type': 'string', 'maxLength': 32, 'x-ui': {'label': 'Aspect', 'placeholder': 'e.g. Showing Up'}},
                'question': {'type': 'string', 'maxLength': 120, 'x-ui': {'label': 'Question', 'placeholder': 'How reliably does the other show up?'}},
                'low': {'type': 'string', 'maxLength': 24, 'x-ui': {'label': '1 Means', 'placeholder': 'Rarely'}},
                'high': {'type': 'string', 'maxLength': 24, 'x-ui': {'label': '5 Means', 'placeholder': 'Always'}},
                'enabled': {'type': 'boolean', 'default': True}}}}},
 'x-best-practice': [
  {'id': 'count', 'label': '4 to 6 Aspects work best', 'rule': 'aspects.enabled.length in [4,6]'},
  {'id': 'question', 'label': 'Every question asks, not tells (ends with ?)', 'rule': 'aspects[].question endsWith ?'},
  {'id': 'neutral', 'label': 'No blame words', 'rule': 'aspects[].question has none of lexicon.blame_words'},
  {'id': 'ends', 'label': 'The two scale ends differ', 'rule': 'aspects[].low != aspects[].high'},
  {'id': 'labels', 'label': 'Both people have a label', 'rule': 'initiator_label && counterparty_label'},
  {'id': 'name', 'label': 'Name is 3 to 60 characters', 'rule': 'name.length in [3,60]'}],
}
PRESETS = {
 'blank': {'name': '', 'summary': '', 'category': 'family', 'initiator_label': '', 'counterparty_label': '', 'name_pattern': '{{relationship.title}}', 'mode': 'basic', 'tolerance': 'standard', 'reminders': 'standard', 'aspects': []},
 'brother-sister': {'name': 'Brother–Sister (My Copy)', 'summary': 'For a brother and sister who want to stay close as adults, see where they agree and talk about the rest.', 'category': 'family', 'initiator_label': 'Brother', 'counterparty_label': 'Sister',
   'name_pattern': '{{relationship.title}}', 'mode': 'basic', 'tolerance': 'standard', 'reminders': 'standard',
   'aspects': [dict(title=a['label'], question=a['question'], low=a['low'], high=a['high'], enabled=True) for a in LEX['lexicon.aspects'][:5]]},
 'co-founders': {'name': 'Co-Founders (My Copy)', 'summary': 'Roles, decision rights, pace, money and how you disagree.', 'category': 'work', 'initiator_label': 'Co-Founder', 'counterparty_label': 'Co-Founder',
   'name_pattern': '{{template.name}} · {{counterparty.first}}', 'mode': 'basic', 'tolerance': 'standard', 'reminders': 'gentle',
   'aspects': [dict(title=a['label'], question=a['question'], low=a['low'], high=a['high'], enabled=True) for a in LEX['lexicon.aspects'] if a['hint'] == 'Co-Founders'] + [dict(title='Money', question=LEX['lexicon.aspects'][6]['question'], low='Not at All', high='Fully', enabled=True)]},
}
def write(out):
    os.makedirs(out + '/schema', exist_ok=True)
    json.dump(SCHEMA, open(out + '/schema/relationship-template.schema.json', 'w'), ensure_ascii=False, indent=1)
    json.dump(PRESETS, open(out + '/schema/template-presets.json', 'w'), ensure_ascii=False, indent=1)
def baked():
    return ('<script>window.AS_TPL_SCHEMA=' + json.dumps(SCHEMA, ensure_ascii=False) + ';window.AS_TPL_PRESETS=' + json.dumps(PRESETS, ensure_ascii=False) +
            ';window.AS_TPL_LEX=' + json.dumps({k: LEX[k] for k in ['lexicon.party_labels', 'lexicon.aspects', 'lexicon.name_patterns', 'lexicon.blame_words']}, ensure_ascii=False) + ';</script>')
