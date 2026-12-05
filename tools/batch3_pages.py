# Batch 3 (5 Dec 2026): Stake VIP pages + Gamdom existing users. Executed inside build_guides.py.
# Facts: Stake help center VIP overview (rakeback 5% of edge; weekly boost Sat 12:30 GMT in VIP Telegram,
# base by VIP level + 7-day wagering; monthly bonus ~15th by email, base + wagering since last monthly);
# CryptoSlate (referral-code rakeback from first bet, reported at 3.5% of edge); Insider Gaming (sports
# wagers count 3x towards VIP progress); Gamdom 2026 reviews (24 levels / 8 tiers Bronze–Opal, instant,
# weekly and monthly rakeback claimed manually, Rank Up bonuses, Daily Surprise, King of the Hill).

_HELP_VIP3 = "https://intercom.help/stake-casino/en/articles/4793501-stake-vip-program-overview"
_X3 = '<style>.res3{grid-template-columns:repeat(3,1fr)}@media(max-width:640px){.res3{grid-template-columns:1fr}}.calc .hint{font-size:13px;color:var(--muted);margin-top:4px}.calc fieldset{border:2px dashed var(--ink);border-radius:6px;padding:14px;margin-top:16px}.calc legend{font-weight:700;padding:0 6px}</style>'
_EDGE3 = ('<option value="1">Stake Originals (about 1% edge)</option>'
          '<option value="3.5" selected>Slots (about 3.5% edge)</option>'
          '<option value="1.5">Live casino tables (about 1.5% edge)</option>'
          '<option value="5">Sports bets (about 5% margin)</option>')

# ---------- Stake monthly bonus calculator ----------
_MB = CALC_CSS + _X3 + """
<div class="calc">
  <div class="row">
    <div><label for="mb-w">Wagered since your last monthly bonus ($)</label><input id="mb-w" type="number" min="0" value="60000"></div>
    <div><label for="mb-g">What you mostly played</label><select id="mb-g">""" + _EDGE3 + """</select></div>
    <div><label for="mb-t">Total wagered on your account ever ($)</label><input id="mb-t" type="number" min="0" value="80000"><div class="hint">Monthly bonuses start at Bronze ($10,000).</div></div>
    <div><label for="mb-e">House edge (%)</label><input id="mb-e" type="number" min="0" step="0.1" value="3.5"></div>
  </div>
  <fieldset><legend>Optional: make it personal</legend>
    <div class="row">
      <div><label for="mb-pb">A monthly bonus you received ($)</label><input id="mb-pb" type="number" min="0" placeholder="e.g. 60"></div>
      <div><label for="mb-pw">What you wagered that month ($)</label><input id="mb-pw" type="number" min="0" placeholder="e.g. 50000"></div>
    </div>
  </fieldset>
  <div class="res res3">
    <div><span>Expected house edge</span><b id="mb-1">$2,100</b></div>
    <div><span>VIP level</span><b id="mb-2">Silver</b></div>
    <div><span>Monthly bonus estimate</span><b id="mb-3">$105–$315</b></div>
  </div>
  <p id="mb-msg" style="margin-top:12px;font-weight:600"></p>
  <p class="terms" style="margin-top:8px">Stake doesn't publish the formula. The rough range assumes 5–15% of the expected house edge; Stake adds a base amount for your VIP level. Add one real bonus for a personal estimate.</p>
</div>
<script>
(function(){
  var $=function(i){return document.getElementById(i)}, f=function(n){return '$'+Math.round(n).toLocaleString('en-US')};
  var L=[[2.5e7,'Diamond'],[1e7,'Platinum VI'],[5e6,'Platinum V'],[2.5e6,'Platinum IV'],[1e6,'Platinum III'],[5e5,'Platinum II'],[2.5e5,'Platinum'],[1e5,'Gold'],[5e4,'Silver'],[1e4,'Bronze']];
  $('mb-g').addEventListener('change',function(){$('mb-e').value=$('mb-g').value;calc()});
  function calc(){
    var w=+$('mb-w').value||0,e=(+$('mb-e').value||0)/100,tot=+$('mb-t').value||0,pb=+$('mb-pb').value||0,pw=+$('mb-pw').value||0,c=w*e,l=null;
    for(var i=0;i<L.length;i++){if(tot>=L[i][0]){l=L[i][1];break}}
    $('mb-1').textContent=f(c); $('mb-2').textContent=l||'Not VIP yet';
    if(!l){$('mb-3').textContent='Not yet';$('mb-msg').textContent='Monthly bonuses start at Bronze – '+f(1e4-tot)+' more in total wagers to go.';return}
    if(pb>0&&pw>0){$('mb-3').textContent=f(pb*w/pw);$('mb-msg').textContent='Based on your own past bonus ('+f(pb)+' on '+f(pw)+').'}
    else{$('mb-3').textContent=f(c*0.05)+'–'+f(c*0.15);$('mb-msg').textContent='Rough range. Add a past monthly bonus above for a personal estimate.'}
  }
  ['mb-w','mb-e','mb-t','mb-pb','mb-pw'].forEach(function(i){$(i).addEventListener('input',calc)}); calc();
})();
</script>"""

GUIDES["stake-monthly-bonus-calculator"] = dict(
 title="Stake Monthly Bonus Calculator ({{MONTH}}) – Estimate Your Monthly Bonus",
 desc="Free Stake monthly bonus calculator: estimate your Stake monthly bonus from your wagering and VIP level, plus when it arrives (around the 15th, by email) and how to make sure you get it.",
 h1="Stake <em>monthly bonus</em> calculator", crumb="Stake monthly bonus calculator",
 lead="Stake's monthly bonus is based on what you've wagered since your last one plus a base amount for your VIP level. The formula isn't public, so here's an honest estimate – and a personal one if you add a bonus you've already had.",
 body=_MB + CMP_CSS + f"""<h2>How the Stake monthly bonus works</h2>
<ul class="list"><li><b>Who gets it:</b> Bronze VIP and up ($10,000 in total wagers).</li><li><b>When:</b> once a month, usually around the 15th – the exact day varies.</li><li><b>How:</b> by email, so your email address must be confirmed.</li><li><b>Size:</b> a base amount for your VIP level, increased by your wagering since the last monthly bonus (<a href="{_HELP_VIP3}" target="_blank" rel="noopener">Stake help center</a>).</li></ul>
<h2>Monthly bonus vs weekly boost</h2>
<table class="cmp">{trow(["","Weekly boost","Monthly bonus"],head=True)}{trow(["From","Bronze","Bronze"])}{trow(["When","Saturdays 12:30 GMT","Around the 15th"])}{trow(["Where","VIP Telegram group","Email"])}{trow(["Based on","Last 7 days + VIP level","Since last monthly + VIP level"])}</table>
<p>Estimate the weekly one with the <a href="../stake-weekly-bonus-calculator/">Stake weekly bonus calculator</a>, and see what Bronze takes in <a href="../how-to-get-stake-bronze/">how to get Stake Bronze</a>.</p>
<div class="note"><b>Didn't get it?</b> Check your spam folder and that your email is confirmed in Stake's settings. Bonuses aren't paid below Bronze.</div>
{box("stake")}""",
 faq=[("When does Stake pay the monthly bonus?","Once a month, usually around the 15th. The exact day varies."),
      ("How is the Stake monthly bonus calculated?","Stake says it's a base amount for your VIP level, increased by what you've wagered since your previous monthly bonus. The exact formula isn't published."),
      ("How do I receive the Stake monthly bonus?","By email. Your email address must be confirmed and you must be Bronze VIP or higher."),
      ("Is this calculator exact?","No – it's an estimate. Adding one monthly bonus you've already received gives a personal estimate.")])

# ---------- How to claim the Stake weekly bonus ----------
GUIDES["how-to-claim-stake-weekly-bonus"] = dict(
 title="How to Claim the Stake Weekly Bonus ({{MONTH}}) – Telegram, Time &amp; Steps",
 desc="How to claim the Stake weekly bonus: reach Bronze, join Stake's VIP Telegram group and claim the boost posted every Saturday at 12:30 GMT. Plus what to do if you can't find it.",
 h1="How to claim the <em>Stake weekly bonus</em>", crumb="How to claim the Stake weekly bonus",
 lead="Stake's weekly boost isn't added to your balance on its own and it isn't on the website – it's posted in a Telegram group you only get into at Bronze. Here's the whole process.",
 body=CMP_CSS + f"""<h2>Step by step</h2>
<ol class="list">
<li><b>Reach Bronze.</b> You need $10,000 in total wagers. See <a href="../how-to-get-stake-bronze/">how to get Stake Bronze</a>.</li>
<li><b>Join the VIP Telegram group.</b> Stake invites you once you reach Bronze. Install Telegram and accept the invite – that group is where the boost appears.</li>
<li><b>Wait for Saturday 12:30 GMT.</b> That's 13:30 in Central Europe in winter and 08:30 on the US East Coast.</li>
<li><b>Open the post and claim.</b> Follow the link or code in Stake's weekly boost post while logged in to your account.</li>
</ol>
<h2>Quick facts</h2>
<table class="cmp">{trow(["","Stake weekly boost"],head=True)}{trow(["Who","Bronze VIP and up"])}{trow(["When","Every Saturday, 12:30 GMT"])}{trow(["Where","Stake's VIP-only Telegram group"])}{trow(["Based on","Your last 7 days of wagering + a base for your VIP level"])}{trow(["Wagering on the boost","None reported"])}</table>
<h2>Can't find your weekly bonus?</h2>
<ul class="list"><li><b>Not Bronze yet:</b> boosts start at Bronze.</li><li><b>Not in the VIP group:</b> the public Stake channels aren't the VIP group. Ask Stake's live support for the invite if you're Bronze and didn't get it.</li><li><b>No play that week:</b> the boost is based on the last 7 days, so a quiet week means a small or no boost.</li><li><b>Fake groups:</b> only trust Stake's official invite. Stake never asks for your password or a deposit to release a boost.</li></ul>
<p>Estimate your boost with the <a href="../stake-weekly-bonus-calculator/">Stake weekly bonus calculator</a>. Monthly bonuses work differently – see the <a href="../stake-monthly-bonus-calculator/">monthly bonus calculator</a>.</p>
{box("stake")}""",
 faq=[("What time is the Stake weekly bonus?","Every Saturday at 12:30 GMT."),
      ("Where do I claim the Stake weekly bonus?","In Stake's VIP-only Telegram group, which you're invited to when you reach Bronze."),
      ("Do I need Telegram for the Stake weekly bonus?","Yes. The weekly boost is posted in the VIP Telegram group, not on the website."),
      ("Who gets the Stake weekly bonus?","Players at Bronze VIP or higher – $10,000 in total wagers.")])

# ---------- Stake rakeback calculator ----------
_RB = CALC_CSS + _X3 + """
<div class="calc">
  <div class="row">
    <div><label for="srb-w">Amount you wager ($)</label><input id="srb-w" type="number" min="0" value="10000"></div>
    <div><label for="srb-g">What you play</label><select id="srb-g">""" + _EDGE3 + """</select></div>
    <div><label for="srb-e">House edge (%)</label><input id="srb-e" type="number" min="0" step="0.1" value="3.5"></div>
  </div>
  <div class="res res3">
    <div><span>Expected house edge</span><b id="srb-1">$350</b></div>
    <div><span>Rakeback at 3.5%</span><b id="srb-2">$12.25</b></div>
    <div><span>Rakeback at 5%</span><b id="srb-3">$17.50</b></div>
  </div>
  <p id="srb-msg" style="margin-top:12px;font-weight:600"></p>
  <p class="terms" style="margin-top:8px">Stake's help center gives 5% of the house edge for VIP rakeback; some 2026 reviews report 3.5% for rakeback started with a referral code. We show both.</p>
</div>
<script>
(function(){
  var $=function(i){return document.getElementById(i)}, f=function(n){return '$'+(Math.round(n*100)/100).toLocaleString('en-US',{minimumFractionDigits:2,maximumFractionDigits:2})};
  $('srb-g').addEventListener('change',function(){$('srb-e').value=$('srb-g').value;calc()});
  function calc(){var w=+$('srb-w').value||0,e=(+$('srb-e').value||0)/100,c=w*e;
    $('srb-1').textContent=f(c);$('srb-2').textContent=f(c*0.035);$('srb-3').textContent=f(c*0.05);
    var pre=Math.min(w,10000)*e;
    $('srb-msg').textContent='Without a code, rakeback only starts at Bronze. On the first $'+Math.min(w,10000).toLocaleString('en-US')+' you wager, that is about '+f(pre*0.035)+'–'+f(pre*0.05)+' you would not get back.';}
  ['srb-w','srb-e'].forEach(function(i){$(i).addEventListener('input',calc)}); calc();
})();
</script>"""

GUIDES["stake-rakeback-calculator"] = dict(
 title="Stake Rakeback Calculator ({{MONTH}}) – How Much Rakeback You Get",
 desc="Free Stake rakeback calculator: see how much rakeback you get on your wagers at 3.5% and 5% of the house edge – and why signing up with a code starts rakeback from your first bet instead of at Bronze.",
 h1="Stake <em>rakeback</em> calculator", crumb="Stake rakeback calculator",
 lead="Stake pays back a share of the house edge on every bet as rakeback. Without a code it only starts at Bronze ($10,000 wagered) – with a code at sign-up it starts from your first bet. Enter your play to see what that's worth.",
 body=_RB + CMP_CSS + f"""<h2>How Stake rakeback works</h2>
<p>Rakeback = <b>amount wagered × house edge × rakeback rate</b>. Wager $10,000 on slots at a 3.5% edge and the expected house edge is $350; at 5% rakeback you get about $17.50 back, win or lose. Stake's help center states 5% of the edge for VIP rakeback (<a href="{_HELP_VIP3}" target="_blank" rel="noopener">source</a>).</p>
<table class="cmp">{trow(["","Without a code","With a code at sign-up"],head=True)}{trow(["Rakeback starts","At Bronze ($10,000 wagered)","From your first bet"])}{trow(["Can it be added later?","–","Only within 24 hours of sign-up"])}{trow(["Weekly and monthly bonuses","From Bronze","From Bronze"])}</table>
<div class="note"><b>Rakeback doesn't make gambling profitable.</b> At 5% you still face 95% of the house edge. It's a small refund on play you'd do anyway.</div>
<p>See also the <a href="../stake-weekly-bonus-calculator/">weekly bonus calculator</a>, <a href="../rakeback-explained/">rakeback explained</a> and <a href="../where-to-enter-stake-promo-code/">where to enter the Stake promo code</a>.</p>
{box("stake")}""",
 faq=[("How much rakeback does Stake give?","Stake's help center states 5% of the house edge for VIP rakeback. Some 2026 reviews report 3.5% for rakeback activated with a referral code."),
      ("When does Stake rakeback start?","At Bronze ($10,000 wagered) – or from your first bet if you signed up with a code."),
      ("Can I add a code to get rakeback on an existing Stake account?","Only within 24 hours of creating the account, under Account › Settings › Offers."),
      ("Is Stake rakeback paid on losing bets?","Yes. Rakeback is based on how much you wager, not on whether you win.")])

# ---------- How to get Stake Bronze ----------
_BZ = CALC_CSS + _X3 + """
<div class="calc">
  <div class="row">
    <div><label for="bz-a">Already wagered on Stake ($)</label><input id="bz-a" type="number" min="0" value="2000"></div>
    <div><label for="bz-g">What you'll mostly play</label><select id="bz-g">""" + _EDGE3 + """</select></div>
    <div><label for="bz-e">House edge (%)</label><input id="bz-e" type="number" min="0" step="0.1" value="3.5"></div>
    <div><label for="bz-d">Wagered per day ($)</label><input id="bz-d" type="number" min="1" value="500"></div>
  </div>
  <div class="res res3">
    <div><span>Still to wager</span><b id="bz-1">$8,000</b></div>
    <div><span>Expected cost to get there</span><b id="bz-2">$280</b></div>
    <div><span>Days at your pace</span><b id="bz-3">16</b></div>
  </div>
  <p id="bz-msg" style="margin-top:12px;font-weight:600"></p>
  <p class="terms" style="margin-top:8px">Expected cost = amount still to wager × house edge – an average; real results swing both ways. Reviews report that sports wagers count 3× towards VIP progress; check your progress bar on Stake.</p>
</div>
<script>
(function(){
  var $=function(i){return document.getElementById(i)}, f=function(n){return '$'+Math.round(n).toLocaleString('en-US')};
  $('bz-g').addEventListener('change',function(){$('bz-e').value=$('bz-g').value;calc()});
  function calc(){var a=+$('bz-a').value||0,e=(+$('bz-e').value||0)/100,d=Math.max(1,+$('bz-d').value||1),left=Math.max(0,10000-a);
    $('bz-1').textContent=f(left);$('bz-2').textContent=f(left*e);$('bz-3').textContent=left?Math.ceil(left/d):'0';
    $('bz-msg').textContent=left?'Reaching Bronze unlocks the weekly boost, monthly bonus and rakeback (if you didn\\'t sign up with a code).':'You\\'re already at Bronze or above.';}
  ['bz-a','bz-e','bz-d'].forEach(function(i){$(i).addEventListener('input',calc)}); calc();
})();
</script>"""

GUIDES["how-to-get-stake-bronze"] = dict(
 title="How to Get Stake Bronze ({{MONTH}}) – What $10,000 Wagered Really Costs",
 desc="How to reach Bronze VIP on Stake: $10,000 in total wagers. What that means in practice, the expected cost on different games, what Bronze unlocks and a calculator for your own pace.",
 h1="How to get <em>Stake Bronze</em>", crumb="How to get Stake Bronze",
 lead="Bronze is Stake's first VIP level, reached at $10,000 in total wagers – not deposits. It unlocks the weekly boost, monthly bonus and rakeback. Here's what getting there actually costs.",
 body=_BZ + CMP_CSS + f"""<h2>Wagered is not deposited</h2>
<p>$10,000 wagered means all your bets added up. A $100 deposit bet over and over can reach it – which is why the real cost is the house edge on that play, not $10,000.</p>
<table class="cmp">{trow(["Game","House edge","Expected cost of $10,000 wagered"],head=True)}{trow(["Stake Originals","About 1%","About $100"])}{trow(["Live casino tables","About 1.5%","About $150"])}{trow(["Slots","About 3.5%","About $350"])}{trow(["Sports bets","About 5% margin","About $500 (but reviews report sports counts 3× towards VIP)"])}</table>
<h2>What Bronze unlocks</h2>
<ul class="list"><li>Weekly boost every Saturday at 12:30 GMT – see <a href="../how-to-claim-stake-weekly-bonus/">how to claim it</a>.</li><li>Monthly bonus by email around the 15th.</li><li>Rakeback, if you didn't already get it with a sign-up code.</li><li>A level-up bonus and access to Stake's VIP Telegram group.</li></ul>
<div class="note"><b>Don't chase Bronze.</b> The weekly and monthly bonuses return a small slice of the house edge – they won't cover the cost of playing more than you planned.</div>
<p>See the next levels in the <a href="../stake-weekly-bonus-calculator/">Stake weekly bonus calculator</a>.</p>
{box("stake")}""",
 faq=[("How much do you need to wager for Stake Bronze?","$10,000 in total wagers."),
      ("Does Stake Bronze require depositing $10,000?","No. It counts total bets, not deposits – the same money bet many times counts each time."),
      ("What do you get at Stake Bronze?","The weekly boost, the monthly bonus, rakeback and a level-up bonus, plus an invite to the VIP Telegram group."),
      ("Do sports bets count more towards Stake VIP?","Reviews report that sports wagers count three times towards VIP progress. Check your progress bar on Stake to confirm.")])

# ---------- Gamdom promo code for existing users ----------
GUIDES["gamdom-promo-code-existing-users"] = dict(
 title="Gamdom Promo Code for Existing Users ({{MONTH}}) – What You Can Get",
 desc="Is there a Gamdom promo code for existing users? The 15% welcome rakeback is for new accounts only – but existing players get instant, weekly and monthly rakeback, Rank Up bonuses, Daily Surprise and races.",
 h1="Gamdom promo code for <em>existing users</em>", crumb="Gamdom promo code for existing users",
 lead="Short answer: no code adds Gamdom's 15% welcome rakeback to an account that already exists. But Gamdom's rewards for existing players are built in – here's what they are and how to claim them.",
 body=CMP_CSS + f"""<h2>Welcome codes are for new accounts only</h2>
<p>A code like dreambig has to be attached at sign-up or within a short window after it. After that, no code can add the welcome offer – and making a second account to get it again breaks Gamdom's terms.</p>
<h2>What existing Gamdom players get</h2>
<table class="cmp">{trow(["Reward","How it works"],head=True)}{trow(["Instant rakeback","A share of the house edge on your bets – claim it whenever it has built up"])}{trow(["Weekly and monthly rakeback","Larger payouts on a timer, based on your level and play"])}{trow(["Rank Up bonuses","A reward each time you climb one of the 24 levels across 8 tiers, from Bronze to Opal"])}{trow(["Daily Surprise","A bonus for players who were active the day before"])}{trow(["Races and King of the Hill","Leaderboard competitions with large prize pools"])}{trow(["VIP club","Invite-only, with a personal manager at the top levels"])}</table>
<p>Rakeback isn't paid automatically – claim it in the <b>Rewards</b> section. Higher levels raise your rates.</p>
<div class="note"><b>Don't wager just to rank up or win races.</b> Leaderboards reward huge volumes, and the expected cost of chasing them is far higher than the prizes most players win.</div>
<h2>New to Gamdom?</h2>
<p>If you don't have an account yet, code dreambig gives 15% rakeback for your first 7 days – see <a href="../how-to-claim-gamdom-bonus/">how to claim the Gamdom bonus</a> and the <a href="../gamdom-rakeback-calculator/">Gamdom rakeback calculator</a>.</p>
{box("gamdom")}""",
 faq=[("Is there a Gamdom promo code for existing users?","No. Welcome codes like dreambig only work at sign-up. Existing players get instant, weekly and monthly rakeback, Rank Up bonuses and races without a code."),
      ("How do I claim Gamdom rakeback?","In the Rewards section of your account. Instant rakeback can be claimed whenever it has built up; weekly and monthly rakeback arrive on a timer."),
      ("How many levels does Gamdom's rewards program have?","24 levels across 8 tiers, from Bronze to Opal."),
      ("Can I get the 15% welcome rakeback on an existing Gamdom account?","No. It's for new accounts only.")])

for _s, _t, _n in [("stake-monthly-bonus-calculator","Stake monthly bonus calculator","stake"),
                   ("how-to-claim-stake-weekly-bonus","How to claim the Stake weekly bonus","stake"),
                   ("stake-rakeback-calculator","Stake rakeback calculator","stake"),
                   ("how-to-get-stake-bronze","How to get Stake Bronze","stake"),
                   ("gamdom-promo-code-existing-users","Gamdom codes for existing users","gamdom")]:
    EXTRA_TITLES[_s] = _t
    EXTRA_NEEDS[_s] = _n
