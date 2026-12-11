---
title: Democratizing Artificial Intelligence
subtitle: Common Inheritance · Open Weights · Binding Accountability · Public Trust Governance
author: David Noble
type: policy-paper
status: draft
review_ready: true
publication_ready: false
---

# Democratizing Artificial Intelligence

**Common Inheritance · Open Weights · Binding Accountability · Public Trust Governance**

Who will control AI, who will benefit, and who will bear its costs? In my [letter to Congress](democratizing-ai.md), I ask for a public share of the wealth AI creates and the freedom to put it to work on our own terms. Consider a library whose archivists teach a search tool to recognize the old names of local streets. The library should be able to keep the model its staff improved and choose where to run it. Its patrons need someone independent of the supplier who can investigate harm. A public royalty on commercial AI sales should help pay for the library’s computing time and for independent safety tests.

## 1. Democratize AI while protecting the public

<a name="knowledge-belongs-to-humanity"></a>

<a name="what-humanity-has-learned-belongs-to-all-of-us"></a>

### Common Inheritance

AI draws on a human record more than 5,500 years in the making. Long before writing, people kept accounts with clay tokens. Discovery, invention, and shared experience reach further back still.[^human-record]

Knowledge is humanity's common inheritance, much like the air we breathe and the oceans we share. It is not the exclusive property of the corporations that develop machines to use it.

Companies have invested extraordinary capital and ingenuity in AI. They can own infrastructure, create original technology, and charge for developing, training, hosting, and maintaining systems. Their contributions deserve compensation. But building a machine that extracts value from accumulated human knowledge does not confer ownership of that knowledge or a perpetual exclusive claim on the useful capabilities derived from it.

U.S. copyright law protects expression and leaves ideas, principles, and discoveries outside copyright.[^copyright] Congress should protect original inventions and creators’ rights as it establishes a governed commons for broadly useful AI. A developer can own the machinery it builds. The knowledge that a teacher, a scientist, or a community contributed to the human record still belongs to that wider inheritance.

The founders of OpenAI raised the question of who would control the technology. In December 2015 the nonprofit called for broad distribution of AI, encouraged its researchers to publish papers and code, and said it would share any patents. On the day of the announcement, Sam Altman told Steven Levy that the AI the nonprofit hoped to develop would be “freely owned by the world.”[^openai-founding][^altman-founding] In September 2016, Elon Musk told Altman that democratizing AI was the best alternative he saw to control by a single company or a small group. He connected that judgment to their decision to found OpenAI.[^musk-founding] These statements expressed a public purpose. They conferred no unconditional legal right to the weights of every future model. The enforceable right and the safety exception proposed here would require legislation.

A company that drills for oil under a federal lease pays a royalty on its production.[^oil-royalty] I propose a public royalty on the revenue a developer earns from selling model access, API calls, or paid AI products, even when it financed the training itself. A resident using a model at home, a library serving its patrons, and a business running a model for its own internal work would owe nothing for that use. Congress should define covered revenue and exemptions, set the rate, and require an independent audit and a public account of receipts and spending.

Why collect a royalty on sales? In fiscal 2026 Oracle earned $10 billion more in revenue than the year before and ended the year with about 21,000 fewer full-time employees worldwide. Oracle says its own use of AI contributed to workforce reductions. Its filings do not say how many jobs AI displaced.[^oracle-workforce] A company can earn more while fewer people draw a paycheck. A royalty on covered AI sales would give the public a return even when the next sale creates no job.

That payment would settle no author's claim. Congress should protect creators’ rights to consent and compensation for the use of their work, require developers to disclose how they obtained training material, and give people a remedy for misuse of personal information. A public right to the weights gives no one a right to publish a person's private records.

<a name="what-it-takes-to-run-a-model-locally"></a>

### Open Weights

Weights are the numerical values a model learns during training. Congress should give everyone the right to obtain the weights of a general-purpose model free of charge for personal, civic, and internal use, unless an independent regulator establishes that unrestricted release poses an exceptional danger. A clear license should let a user keep a copy, inspect it, run it privately, adapt it, and share it. Apply the same rule to a subscription model from OpenAI or Anthropic and to one from a public university. Selling access or a product built on a model would bring the commercial royalty into play.

Microsoft CEO Satya Nadella asks companies to consider what their employees reveal each time they correct a model. Knowing which answer is wrong, and why, is part of the expertise a business has spent years building.[^nadella-ip] Nadella gives a concrete example. Unilever adapted open-weight models to process trade claims. He reports that they performed comparably to a frontier model on Unilever’s own test, at a fraction of the cost, while Unilever kept control of its intellectual property.[^nadella-unilever]

I want the same choice for a person who trains a model on what they know. If I teach a qualifying model to catch mistakes I recognize from thirty years of writing software, downloading my examples alone leaves me paying the supplier or doing the training again. The license should let me take a working copy of the version I trained and run it elsewhere. If the supplier stores my changes separately, I need both those files and the version of the base model they fit. I could keep using that copy for my own work, subject to the rights of clients and colleagues in any material I used.

Open-weight models are indispensable to that independence. But releasing model weights alone does not democratize AI if people lack affordable computing, technical skills, and access to security and safety testing.

Amazon’s Ergo illustrates both the opportunity and the limits of a voluntary release. Amazon publishes several versions of the weights. Its smallest official download is 626 GB. Its license lets a person copy, modify, run, and share the model free of charge, subject to its terms. Amazon reserves a separate agreement for certain businesses that offer the model as a hosted service. An individual can use Ergo locally because Amazon chose to allow it.[^ergo-weights][^ergo-license] Congress should guarantee that choice for every general-purpose model that meets the public release standard.

In December 2026, Chris Dagdigian ran Ergo on one M5 Ultra Mac Studio with 512 GB of memory. He converted Amazon’s higher-precision weights to a smaller format and modified the software that runs the model. With Amazon’s companion draft model helping generate text, his machine produced 23.2 output tokens per second on a 62-token prompt. Yet every attempt he reported at a longer task, writing an access policy for a cloud system, hit his one-hour limit. He demonstrated that a person could adapt the weights and run them locally. How well that setup could replace a hosted assistant for a particular job still has to be tested on that job.[^ergo-local]

MIT researchers found that inexpensive models gained ground on a test of knowledge and reasoning. Their follow-up shows how two systems can grow equally reliable on a one-hour task while the better-funded system still handles much longer assignments.[^meek-models] If the model on my desk can do the work I need, I have a real choice about paying someone else to do it.

What matters to me is who makes that judgment. With my own copy, I can keep my documents on my equipment, use the version I have improved, and decide whether a hosted service is worth its price. A school or library should have the same choice, including the option to pool computing costs with its neighbors.

<a name="independent-safety-review"></a>

### Binding Accountability

Congress must account for what happens after release. Once distributed, model weights cannot reliably be recalled; safeguards can be removed, and powerful systems can be adapted for harmful purposes.[^ai-safety]

Bill Gates asks Congress to require frontier developers to share safety evaluations with the government before release and to withhold models above a dangerous capability threshold in forms whose safeguards can be removed.[^gates] Brad Smith asks for mandatory government evaluations and authority to delay release at the frontier. He also warns that imposing the same requirements on ordinary open-weight projects could burden smaller developers that lack the resources to comply.[^smith] Senator Cantwell’s framework would give independent experts continuing access to test covered systems, require outside audits, and protect whistleblowers.[^cantwell]

Before a sufficiently capable open or closed system is released, an independent regulator should test it against statutory thresholds, including with its safeguards removed where possible. If the evidence shows that unrestricted distribution would pose exceptional danger that available protections cannot contain, the regulator could delay release, allow controlled access, or prohibit distribution of the weights. It should give written reasons and publish them with supporting evidence to the extent security permits. Developers and people denied access should be able to challenge the decision in court and obtain reconsideration when safeguards or capabilities change. The same process must apply to a public laboratory’s model and a private company’s.

Congress should protect independent auditors and whistleblowers who report dangers. When harm occurs, investigators need access to test results, incident reports, and records of who authorized release. Courts must be able to order remedies against the company and any executive found legally responsible. A school that uses AI to deny a student a place must still answer for that decision. The same principle applies in hiring, patient care, and public benefits.

**Who tests and who decides?** Smith suggests considering whether the riskiest frontier research should take place in government or national laboratories, drawing on the way nuclear research is governed.[^smith] One difference matters for release decisions. A laboratory can account for physical material in its custody. Once the public can copy a set of weights, recalling the original does little to contain the risk. Congress should fund secure facilities where qualified teams can evaluate a high-risk model before release. A laboratory that builds a model should submit it to outside evaluators. The regulator makes the release decision.

Congress should put royalty proceeds into an audited fund for libraries, open research, and public computing. National laboratories could use that money to hire independent teams to test frontier models in secure facilities and offer affordable computing time, training, and interoperable tools to universities, libraries, and small firms. Publicly funded general-purpose models that meet the safety standard should carry the same license to keep, run, adapt, and share them. A company using a public facility for proprietary research could pay a separate charge for the cost of that work. The Department of Energy already distinguishes proprietary work at its user facilities from research whose results users intend to publish.[^doe-facilities] The wider royalty would apply to commercial AI revenue whether or not a developer used a public laboratory.

<a name="2-prevent-the-concentration-of-economic-and-political-power"></a>

## 2. Public Trust Governance

Public stewardship gives people the freedom to choose no AI service provider at all. For a library, that means keeping its local search tool. For a regulator, it means being able to investigate a supplier while the public services that depend on it keep running. Concentrated control of the chips, computing infrastructure, and models can put both freedoms out of reach.

The danger is not merely that these corporations become rich. It is that they become too indispensable for government to challenge.

### 2.1 Concentrated wealth and control of essential AI infrastructure

As of December 2, 2026, seven major American technology corporations—Apple, Microsoft, Alphabet, Amazon, Meta, Nvidia, and Tesla—had a combined market valuation exceeding $22 trillion, roughly 13% of worldwide publicly traded equity value.[^valuations][^wfe] That comparison illustrates financial scale, not AI market share; the companies' valuations include businesses outside AI.

The AI economy depends on an interconnected supply chain. Nvidia designs advanced processors; TSMC manufactures leading-edge chips; ASML supplies vital manufacturing equipment. Microsoft, Amazon, and Alphabet operate vast computing infrastructures. Anthropic, OpenAI, Google, and Meta develop models used throughout the economy.

Their economic interests are linked through investments, purchasing commitments, supply agreements, and shared dependence on scarce infrastructure.

Anthropic's November 2026 public offering is revealing. Alongside its IPO, seven major suppliers and technology companies—including Microsoft, Google, Nvidia, AMD, Broadcom, Micron, and TSMC Partners—purchased $26 billion of nonvoting shares.[^anthropic-placement]

The distinction between investment and control matters. Anthropic's filings also show that a separate founder-held Class F share gives its seven co-founders 50.1% of ordinary shareholder voting power. Its Long-Term Benefit Trust separately elects a majority of the board. In other words, enormous financial interests and highly concentrated governance rights coexist, but they operate through different structures.[^anthropic-governance]

The Federal Trade Commission has documented how investments by major cloud providers in AI developers can create exclusivity arrangements, constrain competing relationships, and increase dependence on particular computing suppliers.[^ftc] Congress should ensure that antitrust agencies can enforce competition law against arrangements that shut out alternative suppliers.

Companies controlling essential AI infrastructure can influence who competes, what entry costs, and who captures the rewards. Businesses and workers may generate new value with AI while an increasing share of the returns flows to the owners of chips, computing capacity, and models. Without independent alternatives and effective competition, control of infrastructure can become control of economic opportunity.

Congress should fund worker support while people still have choices. Stanford researchers found that employment among 22- to 25-year-olds in occupations most exposed to AI lagged behind that of their less-exposed peers. Much of the gap arose through reduced hiring. The researchers found little evidence of economy-wide displacement and could not establish how much of the gap AI caused.[^employment] Gates urges Congress to fund retraining and support now and to reconsider tax incentives that favor automation.[^gates]

Congress should pair the royalty on commercial AI sales with windfall taxes on extraordinary AI profits. The royalty would fund institutions everyone can use. The windfall taxes would help displaced workers retrain and support communities losing jobs. In its severe-displacement scenario, Anthropic considers higher capital-gains taxes and levies on AI use.[^anthropic-tax] Smith calls for safety legislation in the first half of 2027.[^smith] I ask Congress to take up the distribution of AI’s gains on that same timetable.

### 2.2 Dependence can destroy practical independence

A university may buy access to a powerful AI service without gaining the ability to operate it independently. A small business may build its operations around a supplier that can change prices, policies, or capabilities at will.

Government faces the same danger. In 2025, Immigration and Customs Enforcement justified its continued reliance on Palantir's proprietary systems by citing existing integrations and the delays involved in replacing them. Its own procurement record illustrates the cost of becoming dependent on a supplier embedded in public operations.[^ice-palantir]

**Access is not independence.**

A government may possess the legal power to regulate a corporation yet lack the practical ability to operate essential services without that corporation's cooperation. If enforcing the law risks disrupting those services, the supplier gains leverage even without making an explicit political demand.

In 2024 U.S. agencies confirmed that Volt Typhoon, a Chinese state-sponsored group, had gained access to networks serving water, energy, communications, and other essential services. They assessed that the intruders were positioning themselves for possible disruption during a crisis.[^infrastructure] More capable AI could compound that existing risk. A water utility should know in advance who can operate its pumps and restore service if its digital supplier is unavailable. Public contracts should give the utility inspection rights and records it can take to another provider. They should also require regular tests showing that the utility can keep water flowing if the supplier leaves. That gives an agency the practical freedom to enforce the law against a supplier.

### 2.3 Economic power must not become political immunity

In May 2025, Nvidia CEO Jensen Huang told reporters there was “no evidence of any chip diversion.” At a Senate hearing on December 3, 2026, he acknowledged that he believed computers containing Nvidia chips were being smuggled. Senator Elizabeth Warren asked how many chips Nvidia had sold to one customer, Megaspeed, and which of them had reached China. Huang said he believed Megaspeed had diverted none. He gave Warren no count.[^huang-warren]

Huang also testified that his affair with a Megaspeed executive continued after he learned that her company was under investigation for possible chip diversion.[^huang-witt] Who at Nvidia could independently check its chief executive’s account, and when did the board learn of the conflict?

Writing in *The New York Times*, Oren Cass compares Nvidia’s reinstatement of Huang with Sam Altman’s return to OpenAI. In both cases, Cass argues, pressure from investors and engineers helped reverse the board’s decision. Directors can have the authority to remove a founder and still be unable to make that decision stick.[^cass]

Senate Banking Committee Chairman Tim Scott directed Nvidia to preserve export records, board minutes, and communications with government officials.[^huang-preservation] Congress can compare those records with the testimony to establish what Nvidia told regulators about Megaspeed and when. In her December 9 address, Warren described a handful of tech CEOs as “walking around like gods” and called for mandatory safety standards and access to civil and criminal remedies.[^warren-governance] The practical question behind her criticism is who can obtain the records and test an executive’s account under oath. A finding of liability must rest on that evidence.

The same standard applies to companies that welcome oversight. Anthropic CEO Dario Amodei has called for independent scrutiny of AI companies.[^amodei] His company counts major chip and cloud suppliers among its investors and works with Palantir and Amazon Web Services to supply AI to U.S. intelligence and defense agencies.[^anthropic-placement][^anthropic-government] Those ties give the public a reason to insist on oversight that works regardless of who runs the company.

Accountability must reach both corporations and the individuals who direct them. Congress must ensure that investigators can obtain evidence, regulators can compel corrective action, and courts can enforce remedies even when doing so threatens enormous financial interests or powerful political relationships.

I ask members of Congress to introduce or cosponsor legislation requiring a public royalty on commercial AI sales. That royalty would give everyone a share in the wealth built on our common inheritance. The right to keep and run a model, independent testing backed by law, and public institutions able to operate on their own terms would give people a say in how that technology is used.

---

## Sources and methodology

### Knowledge, rights, and safety

[^human-record]: Denise Schmandt-Besserat traces accounting with clay tokens to about 8000 BCE and distinguishes it from later written scripts. [*The Evolution of Writing*, University of Texas at Austin](https://sites.utexas.edu/dsb/tokens/the-evolution-of-writing/).

[^nadella-ip]: Satya Nadella, [*The Reverse Information Paradox*, July 12, 2026](https://snscratchpad.com/posts/reverse-information-paradox/).

[^nadella-unilever]: Satya Nadella, [*The Two Frontiers of Intelligence*, December 6, 2026](https://snscratchpad.com/posts/two-frontiers-of-intelligence/). The comparison concerns Unilever’s trade-claims benchmark.

[^openai-founding]: OpenAI, [*Introducing OpenAI*, December 11, 2015](https://openai.com/index/introducing-openai/).

[^altman-founding]: Steven Levy, [interview with Sam Altman, Elon Musk and Greg Brockman, *Wired*, December 11, 2015](https://www.wired.com/2015/12/how-elon-musk-and-y-combinator-plan-to-stop-computers-from-taking-over/). The quoted words are Altman’s.

[^musk-founding]: Sam Altman, [interview with Elon Musk, Y Combinator, September 15, 2016](https://www.ycombinator.com/blog/elon-musk-on-how-to-build-the-future). Musk discusses concentration in the exchange beginning at 11:32.

[^gates]: Bill Gates, [*An open letter to Congress*, December 4, 2026](https://www.gatesnotes.com/work/make-ai-work-for-everyone/reader/an-open-letter-to-congress).

[^smith]: Brad Smith, [*AI safety can’t wait*, Microsoft, December 8, 2026](https://blogs.microsoft.com/blog/2026/12/08/ai-safety-cant-wait/), proposals 1 and 2.

[^cantwell]: Senator Maria Cantwell, [proposed framework for safe and secure frontier AI, October 7, 2026](https://www.commerce.senate.gov/press/dem/release/cantwell-outlines-comprehensive-governance-framework-for-safe-and-secure-frontier-ai/), sections on independent testing, accountability, and public-interest computing.

[^doe-facilities]: U.S. Department of Energy Office of Science, [definition of a scientific user facility](https://science.osti.gov/User-Facilities/Policies-and-Processes/Definition). Proprietary work requires full cost recovery. Nonproprietary work carries no user fee if the user intends to publish the results.

[^copyright]: [17 U.S.C. § 102(b)](https://www.law.cornell.edu/uscode/text/17/102). Copyright protection does not extend to ideas, concepts, principles, methods, or discoveries. This is an existing limit on copyright, not a declaration that trained models or weights are currently public property. The letter advocates a new legal framework for broadly useful AI capabilities.

[^oil-royalty]: Federal onshore oil and gas leases carry a royalty on production under [30 U.S.C. § 226(b)(1)(A)](https://www.law.cornell.edu/uscode/text/30/226). This is the precedent for the proposed AI royalty.

[^ergo-weights]: Amazon lists the three download formats and their sizes in the [Ergo model card](https://huggingface.co/Amazon-FMR/Ergo). The 626 GB figure is the size of the MXFP4 download.

[^ergo-license]: The [Amazon Ergo Open-Weights License](https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md) requires users to retain the license and comply with its acceptable use policy. Section 3 requires a separate agreement before a covered hosting business can offer Ergo if the licensee and its affiliates together exceed US$20 million in gross revenue in any consecutive twelve months. The section exempts internal use and research.

[^ergo-local]: Chris Dagdigian documents the hardware in his [two-Mac setup](https://chrisdag.me/local-llm/amazon-ergo/) and the test results in his [single-Mac follow-up](https://chrisdag.me/local-llm/amazon-ergo/single/). The single-Mac build used a 3-bit conversion of the routed experts from Amazon’s MXFP8 release. The reported speed measures text generation on one prompt. The longer task produced no quality score.

[^meek-models]: In [*Meek Models Shall Inherit the Earth*, §5, figure 5](https://arxiv.org/html/2507.07931v1#S5), Hans Gundlach, Jayson Lynch, and Neil Thompson compare the best score on MMLU-Pro with the best score among models priced at $0.50 to $1 per million tokens. They found the evidence about training budgets inconclusive. [MIT Sloan’s account](https://mitsloan.mit.edu/ideas-made-to-matter/rise-smaller-meek-models-could-democratize-ai-systems) explains the original study. In their [follow-up with Alex Fogelson and Zachary A. Brown, §3.2.2](https://arxiv.org/html/2607.00913v1#S3.SS2.SSS2), the authors distinguish success on a fixed task from the length of task a system can complete reliably.

[^ai-safety]: [*International AI Safety Report 2026*](https://internationalaisafetyreport.org/publication/international-ai-safety-report-2026); [UK AI Security Institute, risks of increasingly capable open-weight models](https://www.aisi.gov.uk/blog/managing-risks-from-increasingly-capable-open-weight-ai-systems). These sources discuss irreversible release, removable safeguards, and risk mitigation.

### Capital concentration, infrastructure, and dependence

[^oracle-workforce]: Oracle’s [fiscal 2025 annual report](https://www.sec.gov/Archives/edgar/data/1341439/000095017025087926/orcl-20250531.htm) and [fiscal 2026 annual report](https://www.sec.gov/Archives/edgar/data/1341439/000119312526277521/orcl-20260531.htm) report about 162,000 and 141,000 full-time employees at their respective fiscal year ends. The revenue comparison covers Oracle’s entire business.

[^employment]: Erik Brynjolfsson, Bharat Chandar, and Ruyu Chen, [August 12, 2026 update to *Canaries in the Coal Mine?*](https://digitaleconomy.stanford.edu/news/canariesaug26/). The authors discuss employment, hiring, and the limits of causal inference in payroll data through June 2026.

[^infrastructure]: CISA, NSA, FBI, and partner agencies, [joint advisory on compromises of U.S. critical infrastructure, February 7, 2024](https://www.ic3.gov/CSA/2024/240207.pdf#page=2), executive summary.

[^anthropic-tax]: Anthropic, [*Economic Policy Framework*](https://www-cdn.anthropic.com/files/4zrzovbb/website/9ea607a5dd67c168093829b701f3a0a6d21156d5.pdf), section on new tax bases and redistribution under severe labor-market disruption. These are possible responses to a scenario.

**Market-capitalization method.** The seven-company values are dated December 2, 2026; the worldwide total is from an earlier 2026 reporting period. The ratio is illustrative, not a same-day market share. The companies' valuations include their non-AI businesses and do not measure their control of the AI market.

[^valuations]: [AnalystHero, historical market-capitalization rankings for December 2, 2026](https://analysthero.com/history/2026-12-02). Apple 5.101 + Nvidia 3.666 + Alphabet 3.587 + Microsoft 3.540 + Amazon 2.839 + Tesla 1.678 + Meta 1.653 = $22.064 trillion.

[^wfe]: [World Federation of Exchanges, November 2026 *Focus* dashboard](https://focus.world-exchanges.org/issue/november-2026/dashboard). The worldwide listed-equity total is approximately $169.104 trillion; 22.064 / 169.104 ≈ 13.05%.

[^anthropic-placement]: [Anthropic, November 20, 2026, IPO close and concurrent placement](https://www.anthropic.com/news/ipo-close); [SEC Form 8-K](https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm). Seven purchasers acquired approximately $26 billion of Class N shares, which have no ordinary voting rights. The transaction demonstrates financial ties, not direct investor control of Anthropic.

[^anthropic-governance]: [Anthropic SEC Form 8-K, November 19–20, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm); [Anthropic final prospectus, SEC](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm). A single Class F share held by an LLC of seven founders carries 50.1% of voting power on matters submitted to shareholders generally; the Long-Term Benefit Trust, through Class T rights, elects a majority of directors. These are distinct governance mechanisms.

[^ftc]: [Federal Trade Commission, January 17, 2025, staff report on major cloud-provider partnerships with AI developers](https://www.ftc.gov/news-events/news/press-releases/2025/01/ftc-issues-staff-report-ai-partnerships-investments-study). Examines potential exclusivity, access-to-compute restrictions, financial rights, and switching costs. The study predates the November 2026 Anthropic placement.

[^ice-palantir]: [U.S. Immigration and Customs Enforcement, April 17, 2025, limited-sources justification for ImmigrationOS](https://iptp-production.s3.amazonaws.com/media/documents/2025.04.17_ICE_Limited_Sources_Justification_for_70CTD022FR0000170.pdf). Documents agency reliance on existing Palantir integrations and urgent continuity requirements; it does not establish an AI-market monopoly.

### Congressional testimony and industry-government relationships

[^warren-governance]: Elizabeth Warren, [address at the Council on Foreign Relations, December 9, 2026](https://www.cfr.org/event/a-conversation-with-senator-elizabeth-warren). [TIME quotes the passage on tech CEOs](https://time.com/article/2026/12/09/elizabeth-warren-ai-big-tech-plans-senate-speech/). Her [December 3 questioning of Jensen Huang](https://www.banking.senate.gov/newsroom/minority/warren-questioning-of-nvidia-ceo-jensen-huang/) is a separate exchange.

[^cass]: Oren Cass, ["To Know Why Jensen Huang Shouldn't Run Nvidia, Just Listen to Him," The New York Times, December 3, 2026](https://www.nytimes.com/2026/12/3/opinion/jensen-huang-hearing-nvidia-big-tech.html). [Republished in The Salt Lake Tribune, December 4, 2026](https://www.sltrib.com/opinion/commentary/2026/12/04/opinion-know-why-jensen-huang/). Cass examines the technology industry's "cult of the founder," the reversals of board decisions involving Huang and Sam Altman, and the consequences of allowing technological achievement to displace corporate governance and democratic accountability.

[^huang-warren]: [Senate Banking Committee transcript of Senator Elizabeth Warren’s questioning, December 3, 2026](https://www.banking.senate.gov/newsroom/minority/warren-questioning-of-nvidia-ceo-jensen-huang). Warren quoted Huang’s May 2025 statement and asked him to account for the chips sold to Megaspeed. [PBS News Hour’s hearing coverage and transcript](https://watch.sdpb.org/video/december-3-2026-pbs-news-hour-full-episode-1796274001/) includes Huang’s testimony about smuggling. [Recording of Warren’s exchange with Huang](https://www.youtube.com/watch?v=G6pdafdgJ3E).

[^huang-witt]: Stephen Witt, [“The Question That Broke Jensen Huang's Facade,” *The New York Times*, December 3, 2026](https://www.nytimes.com/2026/12/03/opinion/jensen-huang-nvidia-testimony-hearing.html). [PBS News Hour’s account from the hearing](https://watch.sdpb.org/video/december-3-2026-pbs-news-hour-full-episode-1796274001/) reports Huang’s testimony about when he learned of the investigation and how long the relationship continued.

[^huang-preservation]: [Senator Tim Scott, December 3, 2026, document-preservation directive to Nvidia](https://www.scott.senate.gov/wp-content/uploads/12.3.2026-Document-Preservation-Letter-NVIDIA.pdf).

[^amodei]: Dario Amodei, [*The Adolescence of Technology*, January 2026](https://darioamodei.com/essay/the-adolescence-of-technology). Advocates independent scrutiny and limits on relationships between AI companies and government.

[^anthropic-government]: [Anthropic and Palantir, November 7, 2024, partnership involving AWS for U.S. intelligence and defense operations](https://www.businesswire.com/news/home/20241107699415/en/Anthropic-and-Palantir-Partner-to-Bring-Claude-AI-Models-to-AWS-for-U.S.-Government-Intelligence-and-Defense-Operations).
