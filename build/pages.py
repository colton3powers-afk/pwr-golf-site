# Page content for the PWR Golf Co. site. Edit copy here, then run make_pages.py.
# Each entry: slug: (title, meta description, <main> inner HTML)

PAGES = {}

# ------------------------------------------------------------------ HOME ----
PAGES["index"] = ("Golf Clubs, Fittings & Repairs in St. Augustine, FL",
"PWR Golf Co. is a family-owned golf shop in St. Augustine, FL. New and pre-owned clubs, launch-monitor fittings, same-day regrips, and trade-ins that pay more in store credit.",
"""
    <section class="hero" aria-labelledby="hero-heading">
      <div class="hero-text">
        <h1 id="hero-heading">Golf clubs. Fittings. Repairs. No nonsense.</h1>
        <p>PWR Golf Co. is a family-owned golf shop on Industry Loop in St. Augustine. We buy, sell, build, and fit golf clubs, and the person selling you a driver has actually pulled a shaft.</p>
        <p class="cta">
          <a href="shop.html" class="button">Shop clubs</a>
          <a href="services.html#fittings" class="button secondary">Book a fitting</a>
        </p>
      </div>
      <img src="images/hero-bench.svg" alt="Illustration of the PWR repair bench: clubs on a pegboard, a shaft clamped in the vise, a loft-and-lie gauge, and a bin of grips" width="1200" height="600">
    </section>

    <section aria-labelledby="services-heading">
      <h2 id="services-heading">What we do</h2>
      <div class="card-grid">
        <article class="card">
          <img src="images/icon-irons.svg" alt="" width="200" height="200">
          <h3>Buy &amp; sell clubs</h3>
          <p>New clubs from the brands we actually play, pre-owned clubs graded on a ten-point scale with photos of each one, plus shafts, grips, and the PWR Finds rack.</p>
          <a href="shop.html">Browse the shop</a>
        </article>
        <article class="card">
          <img src="images/icon-launch-monitor.svg" alt="" width="200" height="200">
          <h3>Fittings</h3>
          <p>Launch-monitor fittings from $75. Bring your current set, hit the clubs you are curious about, and leave with numbers instead of a sales pitch.</p>
          <a href="services.html#fittings">How fittings work</a>
        </article>
        <article class="card">
          <img src="images/icon-wrench.svg" alt="" width="200" height="200">
          <h3>Repair &amp; workshop</h3>
          <p>Regrips while you wait, reshafts, loft and lie adjustments, and custom builds from $25 per club. The bench sits in the middle of the floor, so you can watch.</p>
          <a href="services.html#repair">See repair services</a>
        </article>
      </div>
    </section>

    <section aria-labelledby="trust-heading">
      <h2 id="trust-heading">Why golfers drive to Industry Loop</h2>
      <ul class="trust">
        <li><strong>Honest grading.</strong> Every pre-owned club gets a 1–10 grade and its own photos. The grade on the tag is the grade on the club.</li>
        <li><strong>Trade-ins pay more.</strong> Take store credit instead of cash and we add 20% to the offer.</li>
        <li><strong>Free local pickup.</strong> Order a club or drop clubs for repair and pick up at the counter at no charge.</li>
      </ul>
    </section>

    <section class="visit" aria-labelledby="visit-heading">
      <div>
        <h2 id="visit-heading">Come see us</h2>
        <address>
          1140 Industry Loop, Unit C<br>
          St. Augustine, FL 32084<br>
          <a href="tel:+19045550147">(904) 555-0147</a>
        </address>
        <dl class="hours">
          <dt>Monday – Wednesday</dt><dd>10 AM – 6 PM</dd>
          <dt>Thursday – Friday</dt><dd>10 AM – 7 PM</dd>
          <dt>Saturday</dt><dd>9 AM – 5 PM</dd>
          <dt>Sunday</dt><dd>Closed</dd>
        </dl>
        <p><a href="contact.html" class="button">Directions &amp; contact</a></p>
      </div>
      <img src="images/map-card.svg" alt="Stylized map marking PWR Golf Co. at 1140 Industry Loop, Unit C, St. Augustine" width="600" height="400">
    </section>
""")

# ------------------------------------------------------------------ SHOP ----
PAGES["shop"] = ("Shop Clubs, Shafts & Grips",
"Shop new and pre-owned golf clubs, shafts, and grips at PWR Golf Co. in St. Augustine. Every used club is graded 1–10 and photographed individually.",
"""
    <section class="page-intro" aria-labelledby="shop-heading">
      <h1 id="shop-heading">Shop</h1>
      <p>Four ways to buy from PWR. New clubs when you want the latest, pre-owned when you want value, components when you want to build, and the Finds rack when you want a bargain and a story. Inventory turns over daily, so if you are after something specific, <a href="contact.html">ask us</a> and we will hold it at the counter.</p>
    </section>

    <section aria-labelledby="categories-heading">
      <h2 id="categories-heading">What's on the floor</h2>
      <div class="card-grid">
        <article class="card">
          <img src="images/icon-driver.svg" alt="" width="200" height="200">
          <h3>New clubs</h3>
          <p>Current-year drivers, fairways, hybrids, irons, wedges, and putters. We stock what fits the players who walk in here, not a wall of everything.</p>
        </article>
        <article class="card">
          <img src="images/icon-irons.svg" alt="" width="200" height="200">
          <h3>Used clubs</h3>
          <p>Our biggest section. Every club is inspected, graded 1–10, photographed, and priced to the grade. Trade-ins land here within a day or two.</p>
          <a href="used-clubs.html">Browse used clubs</a>
        </article>
        <article class="card">
          <img src="images/icon-shaft-grip.svg" alt="" width="200" height="200">
          <h3>Shafts &amp; grips</h3>
          <p>Steel and graphite shafts in the flexes people actually use, a full wall of grips, and the bench right there to install them.</p>
        </article>
        <article class="card">
          <img src="images/icon-wedge.svg" alt="" width="200" height="200">
          <h3>PWR Finds</h3>
          <p>Vintage, odd, discounted, and one-of-a-kind. Grades 1–4 and anything too interesting to put on the regular rack.</p>
          <a href="pwr-finds.html">See the Finds rack</a>
        </article>
      </div>
    </section>

    <section aria-labelledby="grading-heading">
      <h2 id="grading-heading">How our grading works</h2>
      <p>Every pre-owned club gets a single number from 1 to 10 written on its tag. Nate grades the head, face, sole, shaft, and grip, then the club is photographed from the angles that show wear. A 9 looks like it was hit a handful of times. A 7 has light bag chatter and a worn grip that we will replace for the cost of the grip. Anything 4 or below goes to the Finds rack and is priced accordingly. If a club ever grades lower in your hands than on its tag, bring it back.</p>
      <img src="images/grade-scale.svg" alt="PWR ten-point grading scale: 1 to 4 PWR Finds bin, 5 to 6 honest wear, 7 to 8 light play wear, 9 to 10 like new" width="800" height="160" class="wide">
    </section>

    <section aria-labelledby="brands-heading">
      <h2 id="brands-heading">Brands we carry</h2>
      <p>Titleist, TaylorMade, Callaway, PING, Mizuno, Cobra, Srixon, and Cleveland on the new wall, with a rotating cast of everything else on the used side. Components from True Temper, KBS, Fujikura, Project X, Golf Pride, Lamkin, and SuperStroke. If you do not see a brand here, ask — we can usually order it at no extra charge with free local pickup.</p>
    </section>
""")

# ------------------------------------------------------------ USED CLUBS ----
PAGES["used-clubs"] = ("Used Golf Clubs, Graded Honestly",
"Pre-owned golf clubs at PWR Golf Co., St. Augustine. Every club graded 1–10, photographed individually, and priced to its grade. Call for today's rack.",
"""
    <section class="page-intro" aria-labelledby="used-heading">
      <h1 id="used-heading">Used clubs, graded honestly</h1>
      <p>This is the section PWR was built on. Our founders started with a habit of buying too many used irons, and the rack still turns over faster than anything else in the store. Everything on it has been inspected and graded by hand, and the price follows the grade, not the logo.</p>
    </section>

    <section aria-labelledby="rack-heading">
      <h2 id="rack-heading">What's on the rack right now</h2>
      <p>Inventory changes every day as trade-ins come in and clubs go out, so we do not publish a live list yet. Here is what is reliably in stock, and the fastest way to check on something specific.</p>
      <div class="card-grid">
        <article class="card">
          <img src="images/icon-driver.svg" alt="" width="200" height="200">
          <h3>Drivers &amp; woods</h3>
          <p>Usually 20–30 drivers and a dozen fairways and hybrids, most within the last four model years. Graded 6–9.</p>
        </article>
        <article class="card">
          <img src="images/icon-irons.svg" alt="" width="200" height="200">
          <h3>Iron sets</h3>
          <p>Game-improvement through players' irons, steel and graphite. We sell complete sets only, 5–PW or 4–PW, never broken up.</p>
        </article>
        <article class="card">
          <img src="images/icon-wedge.svg" alt="" width="200" height="200">
          <h3>Wedges</h3>
          <p>The deepest stock in the shop. Groove wear is graded separately and noted on the tag.</p>
        </article>
        <article class="card">
          <img src="images/icon-putter.svg" alt="" width="200" height="200">
          <h3>Putters</h3>
          <p>Blades, mallets, and a few oddballs. Try them on the indoor green by the bench before you decide.</p>
        </article>
      </div>
      <p class="callout">Looking for something specific? <a href="tel:+19045550147">Call (904) 555-0147</a> during store hours or <a href="contact.html">send us the make, model, and flex</a> and Nate will check the rack and hold it for you.</p>
    </section>

    <section aria-labelledby="scale-heading">
      <h2 id="scale-heading">The grading scale</h2>
      <img src="images/grade-scale.svg" alt="PWR ten-point grading scale: 1 to 4 PWR Finds bin, 5 to 6 honest wear, 7 to 8 light play wear, 9 to 10 like new" width="800" height="160" class="wide">
      <dl class="scale">
        <dt>9–10 · Like new</dt>
        <dd>Hit a few times at most. No face wear, original grip, original shaft band. Priced close to new, which is still well under retail.</dd>
        <dt>7–8 · Light play wear</dt>
        <dd>A season or two of use. Light bag chatter on the crown or topline, face marks that polish out. Our best value, and most of the rack.</dd>
        <dt>5–6 · Honest wear</dt>
        <dd>Played hard but structurally sound. Visible scratches, maybe a sky mark, grips that we will replace. Priced to match.</dd>
        <dt>1–4 · PWR Finds</dt>
        <dd>Cosmetically rough, vintage, or in need of work. These leave the main rack and go to <a href="pwr-finds.html">PWR Finds</a>, where the prices get interesting.</dd>
      </dl>
    </section>

    <section class="cta-band" aria-labelledby="sell-heading">
      <h2 id="sell-heading">Got clubs to sell?</h2>
      <p>Everything on this rack came from a golfer like you. We pay cash or 20% more in store credit.</p>
      <p><a href="trade-in.html" class="button">How trade-ins work</a></p>
    </section>
""")

# ------------------------------------------------------------- PWR FINDS ----
PAGES["pwr-finds"] = ("PWR Finds: Vintage & Discounted Clubs",
"PWR Finds is the curated rack of vintage, odd, and discounted golf clubs at PWR Golf Co. in St. Augustine. Restocked weekly.",
"""
    <section class="page-intro" aria-labelledby="finds-heading">
      <h1 id="finds-heading">PWR Finds</h1>
      <p>The rack by the front window, under the gold sign. PWR Finds is where we put the clubs that do not fit the regular inventory: vintage persimmon woods, a wedge with grooves worn flat but a perfect sole grind, a complete starter set for a kid's first summer, closeouts from a brand that changed its lineup. Grades 1–4 live here, and so does anything too interesting to price normally.</p>
      <img src="images/finds-rack.svg" alt="Illustration of the PWR Finds rack: a row of pre-owned clubs hanging under a gold PWR Finds sign" width="600" height="400" class="wide">
    </section>

    <section aria-labelledby="what-heading">
      <h2 id="what-heading">What qualifies as a Find</h2>
      <div class="card-grid two">
        <article class="card">
          <h3>Vintage &amp; collectible</h3>
          <p>Persimmon, forged blades from the eighties and nineties, putters with a story. Sold as-is and priced for people who will actually play them.</p>
        </article>
        <article class="card">
          <h3>Rough but right</h3>
          <p>Clubs that grade 1–4 cosmetically but are mechanically sound. A beat-up 7-iron still hits a 7-iron.</p>
        </article>
        <article class="card">
          <h3>Closeouts &amp; discontinued</h3>
          <p>New-in-plastic clubs from last year's lineup at a real discount, not a sticker over a sticker.</p>
        </article>
        <article class="card">
          <h3>Project clubs</h3>
          <p>Heads without shafts, shafts without heads, and sets missing one iron. Pat will turn any of them into a playable club at bench rates.</p>
        </article>
      </div>
    </section>

    <section aria-labelledby="restock-heading">
      <h2 id="restock-heading">When the rack restocks</h2>
      <p>Finds are restocked on Thursdays after the week's trade-ins are graded. The best pieces usually go by Saturday afternoon. Tell us on the <a href="contact.html">contact form</a> that you want Finds restock alerts and we will let you know what landed each week.</p>
    </section>
""")

# -------------------------------------------------------------- SERVICES ----
PAGES["services"] = ("Club Fittings & Repair Services",
"Launch-monitor club fittings from $75 and a full repair bench — regrips while you wait, reshafts, loft and lie, custom builds from $25 per club — at PWR Golf Co., St. Augustine.",
"""
    <section class="page-intro" aria-labelledby="services-heading">
      <h1 id="services-heading">Fittings &amp; repair</h1>
      <p>Two things we are obsessive about. A fitting tells you what you should be playing. The bench makes sure what you are playing is built right. Both happen in the middle of the shop floor, not behind a curtain.</p>
    </section>

    <section id="fittings" aria-labelledby="fittings-heading">
      <h2 id="fittings-heading">Club fittings</h2>
      <div class="split">
        <div>
          <p>Every fitting runs on a launch monitor in our indoor bay. Colton does the fittings himself. You hit your current club first so there is a baseline, then work through heads and shafts until the numbers and the feel agree. You leave with a printout of your results and a straight recommendation, even if the recommendation is to keep what you have.</p>
          <dl class="pricing">
            <dt>Driver or single-club fitting</dt><dd>From $75 · about 45 minutes</dd>
            <dt>Iron fitting</dt><dd>From $75 · about 60 minutes</dd>
            <dt>Full-bag fitting</dt><dd>Ask at the counter · about 2 hours</dd>
            <dt>Fitting fee</dt><dd>Credited back when you buy the clubs we fit you into</dd>
          </dl>
          <p><a href="contact.html" class="button">Book a fitting</a></p>
        </div>
        <img src="images/icon-launch-monitor.svg" alt="" width="200" height="200" class="side-icon">
      </div>
    </section>

    <section id="repair" aria-labelledby="repair-heading">
      <h2 id="repair-heading">Repair &amp; workshop</h2>
      <div class="split">
        <div>
          <p>Pat runs the bench. Regrips are done while you wait. Reshafts, loft and lie adjustments, and builds are usually ready the next business day, and we will text you when they are done. Bring the club in, or drop it at the counter with a note.</p>
          <dl class="pricing">
            <dt>Regrip</dt><dd>Cost of the grip plus labor · while you wait</dd>
            <dt>Reshaft</dt><dd>Cost of the shaft plus labor · next business day</dd>
            <dt>Loft &amp; lie adjustment</dt><dd>Per club · same day for sets dropped by noon</dd>
            <dt>Custom build</dt><dd>From $25 per club plus components</dd>
            <dt>Shaft extension or tipping, swing-weighting, ferrule replacement</dt><dd>Ask at the bench</dd>
          </dl>
          <p>Labor is quoted before any work starts. If a club is not worth fixing, Pat will tell you.</p>
        </div>
        <img src="images/icon-wrench.svg" alt="" width="200" height="200" class="side-icon">
      </div>
    </section>

    <section aria-labelledby="faq-heading">
      <h2 id="faq-heading">Common questions</h2>
      <dl class="faq">
        <dt>Do I need an appointment for a fitting?</dt>
        <dd>Yes. The bay is booked in blocks so you are not hitting next to someone else. Walk-ins are welcome for repairs and shopping.</dd>
        <dt>Can I bring my own shaft or grip?</dt>
        <dd>Absolutely. You pay labor only.</dd>
        <dt>Do you work on clubs you did not sell?</dt>
        <dd>Every day. Most of what crosses the bench came from somewhere else.</dd>
        <dt>What about the simulator bays next door?</dt>
        <dd>That is PWR Lounge, our sister spot with sim bays and a bar. Fittings happen here in the shop; the Lounge is for playing Pebble on a Tuesday night.</dd>
      </dl>
    </section>
""")

# -------------------------------------------------------------- TRADE-IN ----
PAGES["trade-in"] = ("Trade In or Sell Your Golf Clubs",
"Sell or trade in your golf clubs at PWR Golf Co. in St. Augustine. Cash offers, or take store credit and we add 20%. Honest grading, no appointment needed.",
"""
    <section class="page-intro" aria-labelledby="trade-heading">
      <h1 id="trade-heading">Trade-in: cash, or 20% more in credit</h1>
      <p>Clean out the garage. We buy drivers, woods, hybrids, iron sets, wedges, and putters from the last ten model years or so, plus anything vintage and interesting. You get a cash offer on the spot, or take store credit and we add 20% to it.</p>
    </section>

    <section aria-labelledby="steps-heading">
      <h2 id="steps-heading">How it works</h2>
      <ol class="steps">
        <li>
          <h3>Bring it in</h3>
          <p>No appointment. Drop the clubs on the counter any time we are open. If it is a whole bag, give us twenty minutes.</p>
        </li>
        <li>
          <h3>We grade it in front of you</h3>
          <p>Nate checks each club and gives it the same 1–10 grade that will go on the tag when we sell it. You see exactly how we arrived at the number.</p>
        </li>
        <li>
          <h3>Cash or credit</h3>
          <p>Take the cash offer, or take store credit with 20% added and put it toward anything in the shop, including fittings and bench work.</p>
        </li>
      </ol>
    </section>

    <section aria-labelledby="accept-heading">
      <h2 id="accept-heading">What we take</h2>
      <div class="split two-lists">
        <div>
          <h3>Yes, please</h3>
          <ul>
            <li>Drivers, fairways, and hybrids from roughly the last ten years</li>
            <li>Complete iron sets (5–PW or 4–PW; partial sets at a lower offer)</li>
            <li>Wedges and putters from any era if they are playable</li>
            <li>Vintage forged irons, persimmon woods, and collectible putters</li>
            <li>Premium aftermarket shafts, with or without heads</li>
          </ul>
        </div>
        <div>
          <h3>Probably not</h3>
          <ul>
            <li>Boxed starter sets from big-box stores</li>
            <li>Cracked heads, rattling clubs, or bent shafts</li>
            <li>Counterfeits (we check, and we will tell you if we find one)</li>
            <li>Bags, balls, shoes, and apparel</li>
          </ul>
        </div>
      </div>
    </section>

    <section class="cta-band" aria-labelledby="quote-heading">
      <h2 id="quote-heading">Want a rough number first?</h2>
      <p>Send us the make, model, shaft, and an honest description of the condition through the contact form and pick “Trade-in quote.” Nate will reply with a range before you load the car.</p>
      <p><a href="contact.html" class="button">Request a quote</a></p>
    </section>
""")

# ----------------------------------------------------------------- ABOUT ----
PAGES["about"] = ("About PWR Golf Co.",
"PWR Golf Co. is a family-owned golf shop in St. Augustine, Florida, started in a garage with a loft-and-lie machine and too many used irons. Meet Colton, Pat, and Nate.",
"""
    <section class="page-intro" aria-labelledby="about-heading">
      <h1 id="about-heading">About PWR</h1>
      <p>No mission statement. We buy, sell, build, and fit golf clubs, and we are obsessive about it.</p>
    </section>

    <section aria-labelledby="story-heading">
      <h2 id="story-heading">From a garage to Industry Loop</h2>
      <p>PWR started the way a lot of good golf shops do: with a loft-and-lie machine bought off a retiring club builder and a habit of buying too many used irons. The garage filled up. Friends started asking us to regrip their sets, then to find them a driver, then to fix the driver they bought somewhere else. Eventually the garage was not big enough, and we moved into a warehouse unit on Industry Loop in St. Augustine.</p>
      <p>We were tired of golf stores that do not know golf. So the bench is in the middle of the showroom floor, every used club gets inspected and graded by hand, and if you want a store where the person selling you a driver has actually pulled a shaft, this is it.</p>
    </section>

    <section aria-labelledby="team-heading">
      <h2 id="team-heading">The three of us</h2>
      <div class="card-grid team">
        <article class="card">
          <img src="images/team-colton.svg" alt="Monogram for Colton, owner and fitter" width="300" height="300">
          <h3>Colton</h3>
          <p class="role">Owner · fitter · buyer</p>
          <p>Runs the fittings and buys the used clubs. If you are getting fit, you are getting fit by Colton, and if you are selling a set, he is the one deciding what it is worth.</p>
        </article>
        <article class="card">
          <img src="images/team-pat.svg" alt="Monogram for Pat, bench builder" width="300" height="300">
          <h3>Pat</h3>
          <p class="role">Bench builder</p>
          <p>Every epoxy joint, every loft-and-lie adjustment, every custom build. Pat has been building clubs longer than some of our customers have been playing.</p>
        </article>
        <article class="card">
          <img src="images/team-nate.svg" alt="Monogram for Nate, floor, simulator and trade-ins" width="300" height="300">
          <h3>Nate</h3>
          <p class="role">Floor · simulator · trade-ins</p>
          <p>Grades the inventory, runs the simulator bay, and handles trade-ins at the counter. The number on the tag is Nate's number.</p>
        </article>
      </div>
    </section>

    <section class="split" aria-labelledby="jaguar-heading">
      <div>
        <h2 id="jaguar-heading">About the jaguar</h2>
        <p>The jaguar has been on our stuff since before we had a storefront. It is Florida's only native big cat: quiet, patient, precise, and not interested in showing off. That is how we think about building a golf club.</p>
        <h2>Next door: PWR Lounge</h2>
        <p>The unit beside us is PWR Lounge, with simulator bays and a bar. Fittings happen in the shop. The Lounge is where you go to play a round with friends when it is ninety-five degrees and raining sideways.</p>
      </div>
      <img src="images/pwr-mark.svg" alt="The PWR jaguar mark: an angular green cat's head on a cream background" width="160" height="160" class="side-icon">
    </section>
""")

# --------------------------------------------------------------- CONTACT ----
PAGES["contact"] = ("Contact & Hours",
"Contact PWR Golf Co. in St. Augustine, FL. Store hours, address, phone, and a form to ask about a club, book a fitting, or get a trade-in quote.",
"""
    <section class="page-intro" aria-labelledby="visit-heading">
      <h1 id="visit-heading">Contact &amp; Hours</h1>
      <p>Fastest answer is a phone call during store hours. For anything else, the form below goes straight to the shop inbox and we reply within one business day.</p>
    </section>

    <section class="visit" aria-labelledby="find-heading">
      <div>
        <h2 id="find-heading">Find us</h2>
        <address>
          1140 Industry Loop, Unit C<br>
          St. Augustine, FL 32084<br>
          <a href="tel:+19045550147">(904) 555-0147</a><br>
          <a href="mailto:shop@pwrgolf.co">shop@pwrgolf.co</a>
        </address>
        <p>Look for the jaguar on the door. Free parking in front of Unit C.</p>
        <h2>Hours</h2>
        <dl class="hours">
          <dt>Monday – Wednesday</dt><dd>10 AM – 6 PM</dd>
          <dt>Thursday – Friday</dt><dd>10 AM – 7 PM</dd>
          <dt>Saturday</dt><dd>9 AM – 5 PM</dd>
          <dt>Sunday</dt><dd>Closed</dd>
        </dl>
      </div>
      <img src="images/map-card.svg" alt="Stylized map marking PWR Golf Co. at 1140 Industry Loop, Unit C, St. Augustine" width="600" height="400">
    </section>

    <section class="contact-form" aria-labelledby="form-heading">
      <h2 id="form-heading">Send us a message</h2>
      <p id="form-intro">Fields marked <span class="req" aria-hidden="true">*</span><span class="visually-hidden">required</span> are required.</p>

      <form method="post" action="https://formspree.io/f/YOUR-FORM-ID" aria-describedby="form-intro">
        <fieldset>
          <legend>Your details</legend>
          <div class="field">
            <label for="name">Full name <span class="req" aria-hidden="true">*</span></label>
            <input type="text" id="name" name="name" autocomplete="name" required minlength="2" aria-describedby="name-hint">
            <p class="hint" id="name-hint">First and last name, so we know who to ask for when you come in.</p>
          </div>
          <div class="field">
            <label for="email">Email <span class="req" aria-hidden="true">*</span></label>
            <input type="email" id="email" name="email" autocomplete="email" required aria-describedby="email-hint">
            <p class="hint" id="email-hint">We reply here. Format: name@example.com</p>
          </div>
          <div class="field">
            <label for="phone">Phone</label>
            <input type="tel" id="phone" name="phone" autocomplete="tel" inputmode="tel"
                   pattern="\\(?[0-9]{3}\\)?[ .\\-]?[0-9]{3}[ .\\-]?[0-9]{4}"
                   title="10-digit US phone number, for example (904) 555-0147"
                   aria-describedby="phone-hint">
            <p class="hint" id="phone-hint">Optional. 10 digits, for example (904) 555-0147. We only call if you ask us to.</p>
          </div>
          <div class="field">
            <label for="zip">ZIP code</label>
            <input type="text" id="zip" name="zip" autocomplete="postal-code" inputmode="numeric"
                   pattern="[0-9]{5}" maxlength="5" title="5-digit ZIP code" aria-describedby="zip-hint">
            <p class="hint" id="zip-hint">Optional. 5 digits. Helps us tell you whether you qualify for free local pickup.</p>
          </div>
        </fieldset>

        <fieldset>
          <legend>What can we help with?</legend>
          <div class="field">
            <label for="topic">Topic <span class="req" aria-hidden="true">*</span></label>
            <select id="topic" name="topic" required aria-describedby="topic-hint">
              <option value="">Choose one…</option>
              <option value="club">Question about a club in stock</option>
              <option value="fitting">Book a fitting</option>
              <option value="repair">Repair or regrip</option>
              <option value="trade">Trade-in quote</option>
              <option value="other">Something else</option>
            </select>
            <p class="hint" id="topic-hint">Picking the right topic sends your message to the right person: Colton for fittings, Pat for repairs, Nate for trade-ins.</p>
          </div>
          <fieldset class="choice-group">
            <legend>How should we reply? <span class="req" aria-hidden="true">*</span></legend>
            <div class="choice"><input type="radio" id="reply-email" name="reply" value="email" required checked><label for="reply-email">Email</label></div>
            <div class="choice"><input type="radio" id="reply-phone" name="reply" value="phone"><label for="reply-phone">Phone call</label></div>
            <div class="choice"><input type="radio" id="reply-text" name="reply" value="text"><label for="reply-text">Text message</label></div>
          </fieldset>
          <fieldset class="choice-group">
            <legend>I'm interested in (optional)</legend>
            <div class="choice"><input type="checkbox" id="int-used" name="interests" value="used"><label for="int-used">Used club alerts</label></div>
            <div class="choice"><input type="checkbox" id="int-finds" name="interests" value="finds"><label for="int-finds">PWR Finds restocks</label></div>
            <div class="choice"><input type="checkbox" id="int-lounge" name="interests" value="lounge"><label for="int-lounge">PWR Lounge sim-bay events</label></div>
          </fieldset>
          <div class="field">
            <label for="message">Message <span class="req" aria-hidden="true">*</span></label>
            <textarea id="message" name="message" rows="6" required minlength="10" maxlength="1000" aria-describedby="message-hint"></textarea>
            <p class="hint" id="message-hint">10 to 1,000 characters. If it's about a specific club, include the brand, model, and the grade shown on the tag.</p>
          </div>
        </fieldset>

        <p class="form-actions">
          <button type="submit">Send message</button>
          <button type="reset" class="secondary">Clear form</button>
        </p>
      </form>
    </section>
""")
