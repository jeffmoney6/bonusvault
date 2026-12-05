# Roobet promo code for existing users. Executed inside build_guides.py.
# Facts checked 5 Dec 2026 (Casino.org, CryptoSlate, TheLines, SI): RooWards instant rakeback (claim every
# 30 minutes), daily (resets 00:00 UTC, builds up to 72h), weekly (Saturdays), monthly (1st), weekly raffle
# $100,000 with 1 entry per $250 wagered and 100 winners, Rakeboosts.

GUIDES["roobet-promo-code-existing-users"] = dict(
 title="Roobet Promo Code for Existing Users ({{MONTH}}) – What You Can Actually Get",
 desc="Is there a Roobet promo code for existing users? Welcome codes are for new accounts only – but existing players get RooWards rakeback, daily, weekly and monthly bonuses and a $100,000 weekly raffle. Here's how to claim them.",
 h1="Roobet promo code for <em>existing users</em>", crumb="Roobet promo code for existing users",
 lead="Short answer: no code gives an existing Roobet account the welcome cashback, and sites promising one are wrong. But existing players don't need a code – Roobet's rewards are built in. Here's what you can claim and when.",
 body=CMP_CSS + f"""<h2>Welcome codes are for new accounts only</h2>
<p>A code like vaulrbonus is entered when you sign up and gives new players 20% cashback for their first 7 days. Once your account exists, no code can add that offer. "Existing user codes" you see online usually just repeat a referral code that only works at sign-up.</p>
<h2>What existing Roobet players get</h2>
<table class="cmp">{trow(["Reward","How it works","When"],head=True)}{trow(["Instant rakeback","Part of the house edge on your bets, paid back in cash with no wagering","Claim every 30 minutes"])}{trow(["Daily bonus","Grows with your RooWards level and play","Resets 00:00 UTC; builds up for up to 72 hours"])}{trow(["Weekly bonus","Based on your level and the week's play","Released on Saturdays; expires after 7 days"])}{trow(["Monthly bonus","Based on your level and the month's play","Released on the 1st of each month"])}{trow(["Weekly raffle","$100,000 prize pool, 100 winners","1 entry per $250 wagered in the week"])}{trow(["Rakeboosts","Temporary boosts to your rakeback rates","Check the Rewards section"])}</table>
<p>Rewards aren't paid automatically – you claim them yourself in the <b>Rewards</b> section of your account. Part of each reward goes into the Vault, which unlocks over time, so check in regularly or it can expire.</p>
<h2>How to get more from RooWards</h2>
<ul class="list"><li><b>Claim on time:</b> daily rewards stop building after 72 hours and weekly rewards expire after 7 days.</li><li><b>Watch for Rakeboosts</b> before a session – they raise your rates for a limited time.</li><li><b>Don't wager just for raffle tickets:</b> one ticket per $250 wagered costs far more in expected house edge than the average prize.</li></ul>
<div class="note"><b>Making a second account to get the welcome cashback again breaks Roobet's terms</b> and can get both accounts closed.</div>
<h2>New to Roobet?</h2>
<p>If you don't have an account yet, sign up with code vaulrbonus for 20% cashback on your first 7 days – see <a href="../roobet-cashback/">Roobet cashback explained</a> and <a href="../how-to-claim-roobet-bonus/">how to claim the Roobet bonus</a>. Comparing options? Read <a href="../stake-vs-roobet/">Stake vs Roobet</a>.</p>
{box("roobet")}""",
 faq=[("Is there a Roobet promo code for existing users?","No. Welcome codes like vaulrbonus only work at sign-up. Existing players get RooWards rakeback, daily, weekly and monthly bonuses and the weekly raffle without a code."),
      ("How do I claim Roobet rewards?","In the Rewards section of your account. Instant rakeback can be claimed every 30 minutes, daily rewards build for up to 72 hours, weekly rewards arrive on Saturdays and monthly rewards on the 1st."),
      ("How does the Roobet weekly raffle work?","You get one entry for every $250 wagered during the week. The prize pool is $100,000, shared by 100 winners."),
      ("Can I get Roobet's welcome cashback on an existing account?","No. The 20% cashback for 7 days is for new accounts only.")])
EXTRA_TITLES["roobet-promo-code-existing-users"] = "Roobet codes for existing users"
EXTRA_NEEDS["roobet-promo-code-existing-users"] = "roobet"
