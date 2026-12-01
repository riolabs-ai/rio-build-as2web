from kit import *
from reg import add
G = 'Account Lifecycle · Sign Up and Sign In'

def trustline():
    return f'<p class="flex items-start gap-2 text-xs text-muted-foreground">{ic("lock", "mt-0.5 size-3.5 shrink-0 text-deep")}<span>{t("{{copy.sealed}}")}</span></p>'
def heading(kick, title, sub):
    return f'<div class="space-y-1.5"><p class="text-xs font-semibold uppercase tracking-wider text-deep">{kick}</p><h1 class="text-2xl font-bold tracking-tight text-primary">{title}</h1><p class="text-base text-foreground">{sub}</p></div>'
def pw(id, label, ac, hint=''):
    return (f'<div class="space-y-1.5"><div class="flex items-center justify-between"><label for="{id}" class="text-sm font-medium text-foreground">{label}</label>'
            f'<button type="button" class="text-xs font-medium text-deep hover:underline" onclick="var i=document.getElementById(\'{id}\');i.type=i.type===\'password\'?\'text\':\'password\';this.textContent=i.type===\'password\'?\'Show\':\'Hide\'">Show</button></div>'
            f'<input id="{id}" type="password" class="{INPUT}" autocomplete="{ac}" required {f"aria-describedby={id}-h" if hint else ""}>'
            + (f'<p class="text-xs text-muted-foreground" id="{id}-h">{hint}</p>' if hint else '') + f'<p class="flex items-center gap-1 text-xs font-medium text-gap" data-err="{id}" hidden>{ic("alert", "size-3.5")}Enter a password.</p></div>')
def divider(): return '<div class="flex items-center gap-3 text-xs text-muted-foreground"><span class="h-px flex-1 bg-border"></span>or<span class="h-px flex-1 bg-border"></span></div>'
def box(inner): return f'<section class="space-y-5 rounded-lg border bg-card p-5 shadow-sm sm:p-6">{inner}</section>'

def build():
    # ---- sign up ----
    su = box(heading('Create Your Account', 'Start Free', 'An account keeps your relationships and answers saved. No card needed.') +
      f'<form class="space-y-4" data-mock-submit="verify-email.html" novalidate>'
      f'<div class="grid gap-4 sm:grid-cols-2">{field("su-first", "First Name", value="", ph="Marcus", attrs="autocomplete=given-name", req=True, err="Enter your first name.")}{field("su-last", "Last Name", ph="Reyes", attrs="autocomplete=family-name")}</div>'
      f'{field("su-email", "Email", "email", ph="you@example.com", hint="We send sign-in links and invites here. Never shared.", attrs="autocomplete=email", req=True, err="Enter an email like name@example.com.")}'
      f'{pw("su-pw", "Password", "new-password", "At least 8 characters. A short sentence works well.")}'
      f'<div class="space-y-2 rounded-md border bg-paper p-3"><label class="flex items-start gap-2 text-sm"><input type="checkbox" id="su-terms" required class="mt-0.5 size-4 accent-[hsl(var(--action))]"><span>I Agree to the <a class="text-deep underline" href="../site/07-legal/wireframe.html">Terms</a> and <a class="text-deep underline" href="../site/07-legal/wireframe-privacy.html">Privacy Policy</a></span></label>'
      f'<p class="flex items-center gap-1 text-xs font-medium text-gap" data-err="su-terms" hidden>{ic("alert", "size-3.5")}Please agree to continue.</p>'
      f'<label class="flex items-start gap-2 text-sm"><input type="checkbox" id="su-news" class="mt-0.5 size-4 accent-[hsl(var(--action))]"><span>Product News (Optional)</span></label><p class="pl-6 text-xs text-muted-foreground">Off by default. Turn it on or off later in Settings.</p></div>'
      f'{submit("Create Account")}</form>{divider()}'
      f'{btn("Email Me a Sign-In Link Instead", "magic-link.html", "outline", "mail", full=True)}'
      f'<p class="text-center text-sm text-muted-foreground">Already Have an Account? <a href="sign-in.html" class="font-medium text-deep hover:underline">Sign In</a></p>{trustline()}')
    add('auth-sign-up', 'Sign Up (Standalone)', G, 'v22/sign-up.html', auth_page('Sign Up', su), note='Standalone sign-up for people who arrive without a template. Wizard Stage 4 stays the main path.')

    def signin(variant=''):
        top = ''
        if variant == 'out': top = note('You’re Signed Out', 'Sign in again whenever you like. Your relationships are saved.', 'synch')
        if variant == 'err': top = note('That Didn’t Match', 'Check the email and password and try again, or get a sign-in link by email. After 5 tries we’ll ask you to wait 15 minutes.', 'gap')
        if variant == 'exp': top = note('Please Sign In Again', 'You were signed out after 30 days without a visit, to keep your answers safe.', 'status', icon='clock')
        return box(heading('Welcome Back', 'Sign In', 'Pick up where you left off.') + top +
          f'<form class="space-y-4" data-mock-submit="dashboard.html" novalidate>{field("si-email", "Email", "email", "marcus.reyes@example.com" if variant == "err" else "", "you@example.com", attrs="autocomplete=email", req=True, err="Enter your email.")}'
          f'{pw("si-pw", "Password", "current-password")}<div class="flex items-center justify-between gap-2"><label class="flex items-center gap-2 text-sm"><input type="checkbox" class="size-4 accent-[hsl(var(--action))]" checked data-pref="auth.remember" data-quiet>Keep Me Signed In</label>'
          f'<a href="forgot-password.html" class="text-sm font-medium text-deep hover:underline">Forgot Password?</a></div>{submit("Sign In")}</form>{divider()}'
          f'{btn("Email Me a Sign-In Link", "magic-link.html", "outline", "mail", full=True)}'
          f'<p class="text-center text-sm text-muted-foreground">New Here? <a href="sign-up.html" class="font-medium text-deep hover:underline">Create an Account</a></p>'
          f'<p class="text-center text-xs text-muted-foreground">Invited by someone? {t("{{copy.come_back}}")}</p>')
    add('auth-sign-in', 'Sign In', G, 'v22/sign-in.html', auth_page('Sign In', signin()), note='Closes the "no standalone Sign In" gap from 11-29.')
    add('auth-sign-in-out', 'Sign In · Signed Out', G, 'v22/sign-in-signed-out.html', auth_page('Signed Out', signin('out')))
    add('auth-sign-in-error', 'Sign In · Didn’t Match (No Red)', G, 'v22/sign-in-error.html', auth_page('Sign In', signin('err')), note='Neutral wording: never says which of email or password was wrong (no account enumeration).')
    add('auth-session-expired', 'Sign In · Session Expired', G, 'v22/session-expired.html', auth_page('Sign In Again', signin('exp')))

    ml = box(heading('Sign-In Link', 'Check Your Email', 'We sent a link to <strong>marcus.reyes@example.com</strong>. It works once and for 15 minutes.') +
      f'<form class="space-y-3" data-mock-submit="dashboard.html" data-toast-ok="Signed In"><div class="space-y-1.5"><label for="ml-code" class="text-sm font-medium">Or Enter the 6-Digit Code</label>'
      f'<input id="ml-code" inputmode="numeric" autocomplete="one-time-code" maxlength="7" placeholder="123 456" class="{INPUT} text-center text-lg tracking-[0.3em]" required></div>{submit("Sign In")}</form>'
      f'<div class="flex flex-wrap items-center justify-between gap-2 text-sm"><button type="button" class="font-medium text-deep hover:underline" data-toast="New Link Sent">Send a New Link</button><a href="sign-in.html" class="font-medium text-deep hover:underline">Use a Different Email</a></div>'
      + note('Didn’t Get It?', 'Check spam or promotions. Links come from AlignSynch and never ask for your password.', 'neutral', icon='mail'))
    add('auth-magic-link', 'Magic Link · Check Your Email', G, 'v22/magic-link.html', auth_page('Check Your Email', ml))

    fp = box(heading('Password Help', 'Reset Your Password', 'Enter your email and we’ll send a reset link.') +
      f'<form class="space-y-4" data-mock-submit="forgot-password-sent.html" novalidate>{field("fp-email", "Email", "email", ph="you@example.com", attrs="autocomplete=email", req=True, err="Enter your email.")}{submit("Send Reset Link")}</form>'
      f'<p class="text-center text-sm"><a href="sign-in.html" class="font-medium text-deep hover:underline">Back to Sign In</a></p>')
    add('auth-forgot', 'Forgot Password', G, 'v22/forgot-password.html', auth_page('Reset Your Password', fp))
    fps = box(heading('Password Help', 'Check Your Email', 'If an account uses that email, a reset link is on its way. It works for 1 hour.') +
      note('Same Answer Either Way', 'We show this message whether or not the email has an account, so nobody can use this page to find out who uses AlignSynch.', 'neutral', icon='shield') +
      f'<div class="flex flex-wrap gap-2">{btn("Back to Sign In", "sign-in.html", "outline")}{btn("Send Again", None, "ghost", attrs="data-toast=\'Sent Again\'")}</div>')
    add('auth-forgot-sent', 'Forgot Password · Link Sent', G, 'v22/forgot-password-sent.html', auth_page('Check Your Email', fps))

    meter = ''.join(f'<span class="h-1.5 flex-1 rounded-full {c}"></span>' for c in ['bg-scale-1', 'bg-scale-3', 'bg-scale-5', 'bg-line'])
    rp = box(heading('Password Help', 'Choose a New Password', 'For marcus.reyes@example.com.') +
      f'<form class="space-y-4" data-mock-submit="sign-in.html" data-toast-ok="Password Changed. Other Devices Were Signed Out." novalidate>{pw("rp-1", "New Password", "new-password", "At least 8 characters.")}'
      f'<div><div class="flex gap-1" aria-hidden="true">{meter}</div><p class="mt-1 flex items-center gap-1 text-xs text-muted-foreground"><span aria-hidden="true">◐</span>Strength: Good</p></div>'
      f'{pw("rp-2", "Confirm New Password", "new-password")}<label class="flex items-center gap-2 text-sm"><input type="checkbox" checked class="size-4 accent-[hsl(var(--action))]">Sign Out My Other Devices</label>{submit("Save New Password")}</form>')
    add('auth-reset', 'Reset Password · New Password', G, 'v22/reset-password.html', auth_page('New Password', rp), note='Strength meter uses the apricot-to-sage scale tokens, never red.')
    rx = box(heading('Password Help', 'This Link Has Expired', 'Reset links work for 1 hour and only once. Ask for a new one.') + f'{btn("Send a New Link", "forgot-password.html", full=True)}<p class="text-center text-sm"><a href="sign-in.html" class="font-medium text-deep hover:underline">Back to Sign In</a></p>')
    add('auth-reset-expired', 'Reset Password · Link Expired', G, 'v22/reset-password-expired.html', auth_page('Link Expired', rx))

    ve = box(heading('One Last Step', 'Confirm Your Email', 'We sent a link to <strong>marcus.reyes@example.com</strong>. Confirming lets us send your invites and results safely.') +
      f'<ol class="space-y-2 text-sm">' + ''.join(f'<li class="flex items-center gap-2">{chip(w, tn, i)}<span>{x}</span></li>' for w, tn, i, x in [('Done', 'synch', '✓', 'Account created'), ('Next', 'status', '◷', 'Open the email and press Confirm'), ('Then', 'neutral', '○', 'Set up your first relationship')]) + '</ol>'
      f'<div class="flex flex-wrap gap-2">{btn("I’ve Confirmed", "verify-email-done.html")}{btn("Resend Email", None, "outline", attrs="data-toast=\'Sent Again\'")}</div>'
      f'<p class="text-sm text-muted-foreground">Wrong email? <a href="settings-profile.html" class="font-medium text-deep hover:underline">Change It</a>. You can keep setting up meanwhile. If you press Send Invite before confirming, it goes out the moment you confirm.</p>')
    add('auth-verify', 'Email Verification · Check Inbox', G, 'v22/verify-email.html', auth_page('Confirm Your Email', ve), note='#1272: sign-up itself makes no email promise; this screen only appears for the standalone sign-up.')
    vd = box(f'<div class="flex size-12 items-center justify-center rounded-full bg-synch-tint text-synch">{ic("checkc", "size-6")}</div>' + heading('All Set', 'Email Confirmed', 'Thanks, Marcus. Let’s set up your first relationship.') +
      note('Your Invite Is on Its Way', 'If you pressed Send Invite before confirming, it went out just now. You can cancel it from the relationship’s Members tab until they open it.', 'synch', '', 'mail') +
      f'{btn("Continue", "onboarding.html", full=True)}')
    add('auth-verified', 'Email Verification · Confirmed', G, 'v22/verify-email-done.html', auth_page('Email Confirmed', vd))

    # ---- member onboarding (after standalone sign-up) ----
    cats = ''.join(f'<label class="flex cursor-pointer items-center gap-2 rounded-md border bg-background p-3 has-[:checked]:border-action has-[:checked]:bg-status"><input type="radio" name="ob-cat" value="{k}" class="size-4 accent-[hsl(var(--action))]" {"checked" if k == "family" else ""} data-pref="onboarding.category" data-quiet><span class="font-medium">{l}</span><span class="ml-auto text-xs text-muted-foreground">{h}</span></label>'
                   for k, l, h in [('family', 'Family', 'Siblings, parents'), ('couples', 'Couples', 'Partners'), ('work', 'Work', 'Co-founders, teams'), ('friends', 'Friends', 'Roommates, friends')])
    ob = box(f'<div class="flex items-center gap-1" aria-label="Step 1 of 3">' + ''.join(f'<span class="h-1.5 flex-1 rounded-full {"bg-action" if i == 0 else "bg-line"}"></span>' for i in range(3)) + '</div>' +
      heading('Step 1 of 3 · About You', 'Who Do You Want to Align With?', 'We’ll suggest a template. You can change it any time.') + f'<fieldset class="grid gap-2"><legend class="sr-only">Relationship Type</legend>{cats}</fieldset>'
      + f'<div class="space-y-1.5">{field("ob-label", "What Do You Call Yourself in It?", value="", ph="e.g. Brother", hint="Optional. Type to see ideas. Saved as your default label.", attrs="data-suggest=lexicon.party_labels data-pref=user.my_label data-quiet autocomplete=off")}</div>'
      + f'<div class="rounded-md border bg-paper p-3"><p class="font-medium text-primary">Your Privacy, in One Line</p><p class="mt-1 text-sm">{t("{{copy.sealed}}")} <a class="text-deep underline" href="privacy-center.html">How It Works</a></p></div>'
      + f'<div class="flex flex-wrap justify-between gap-2">{btn("Skip for Now", "dashboard-first.html", "ghost")}{btn("See Suggested Templates", "onboard-modal.html", icon="arrow")}</div>')
    add('onb-member', 'Member Onboarding · Step 1 (After Sign-Up)', 'Onboarding Path', 'v22/onboarding.html', auth_page('Welcome', ob, aside=False), note='Saved preference: the label you type here pre-fills every new template (user.my_label).')
