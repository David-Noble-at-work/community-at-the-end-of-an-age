---
title: Democratizing Artificial Intelligence
author: David Noble
type: policy-paper
status: draft
review_ready: true
publication_ready: false
---

## 1. Democratize AI while protecting the public

<a name="knowledge-belongs-to-humanity"></a>

### What humanity has learned belongs to all of us

Artificial intelligence draws upon more than 5,000 years of recorded human knowledge and an even longer history of discovery, invention, and shared experience.

Knowledge is humanity's common inheritance, much like the air we breathe and the oceans we share. It is not the exclusive property of the corporations that develop machines to use it.

Companies have invested extraordinary capital and ingenuity in AI. They can own infrastructure, create original technology, and charge for developing, training, hosting, and maintaining systems. Their contributions deserve compensation. But building a machine that extracts value from accumulated human knowledge does not confer ownership of that knowledge or a perpetual exclusive claim on the useful capabilities derived from it.

U.S. copyright law already distinguishes protected expression from ideas, principles, and discoveries, which cannot themselves be copyrighted.[^copyright] It does not follow that today's law makes trained model weights public property. I am asking Congress to establish a new boundary: broadly useful AI capabilities should become part of a governed technological commons, rather than remain exclusively controlled by those with the capital to train them.

Congress should require developers of general-purpose models to publish their weights, the numerical values learned during training. Anyone should be able to obtain a copy free of charge, keep it, run it privately, adapt it, and pass it on. That right should apply to models from Anthropic and OpenAI on the same terms as to a model trained at a public university. Developers could still sell subscriptions. The law would guarantee everyone the option to take a copy and leave.

A company that drills for oil under a federal lease pays a royalty on what it takes from public land.[^oil-royalty] I propose a public royalty owed by a developer when it turns a model trained on our common inheritance into a commercial product or paid service. The obligation would apply even if the developer paid every training bill itself. Someone who downloads the weights to run at home would owe no royalty. Congress should set the rate and require a public accounting of what developers pay.

That payment would settle no author's claim. Congress should protect creators’ rights to consent and compensation for the use of their work, require developers to disclose how they obtained training material, and give people a remedy for misuse of personal information. A public right to the weights gives no one a right to publish a person's private records.

### What it takes to run a model locally

By *democratizing AI*, I mean more than cheaper access to corporate services. Individuals, universities, businesses, communities, and public institutions should have the practical freedom to develop, run, inspect, modify, maintain, and replace capable AI systems without seeking continuing permission from a dominant supplier. Publicly controlled computing, usable licenses, and independently deployable models can make that possible.

Open-weight models are indispensable to that independence. But releasing model weights alone does not democratize AI if people lack affordable computing, technical skills, and access to security and safety testing.

Amazon’s Ergo illustrates both the opportunity and the limits of a voluntary release. Amazon publishes several versions of the weights. Its smallest official download is 626 GB. Its license lets a person copy, modify, run, and share the model free of charge, subject to its terms. Amazon reserves a separate agreement for certain businesses that offer the model as a hosted service. An individual can use Ergo locally because Amazon chose to allow it. Congress should guarantee that choice to users of every general-purpose model.[^ergo-weights][^ergo-license]

In December 2026, Chris Dagdigian ran Ergo on one M5 Ultra Mac Studio with 512 GB of memory. He converted Amazon’s higher-precision weights to a smaller format and modified the software that runs the model. With Amazon’s companion draft model helping generate text, his machine produced 23.2 output tokens per second on a 62-token prompt. Yet every attempt he reported at a longer task, writing an access policy for a cloud system, hit his one-hour limit. He demonstrated that a person could adapt the weights and run them locally. How well that setup could replace a hosted assistant for a particular job still has to be tested on that job.[^ergo-local]

MIT researchers found that inexpensive models gained ground on a test of knowledge and reasoning. Their follow-up shows how two systems can grow equally reliable on a one-hour task while the better-funded system still handles much longer assignments.[^meek-models] If the model on my desk can do the work I need, I have a real choice about paying someone else to do it.

What matters to me is who makes that judgment. With my own copy, I can keep my documents on my equipment and keep working if a service closes. A school or library should have the same choice, including the option to pool computing costs with its neighbors.

### Independent safety review

Congress must account for what happens after release. Once distributed, model weights cannot reliably be recalled; safeguards can be removed, and powerful systems can be adapted for harmful purposes.[^ai-safety]

**Safety must be an enforceable obligation, not a corporate privilege.** Require independent, capability-based assessment of sufficiently powerful open-weight and proprietary systems alike, including testing after safeguards are removed. Where independent evidence shows exceptional dangers that available protections cannot control, narrowly tailored release restrictions may be warranted. Such decisions must be made under public rules, independently reviewed, and reconsidered as evidence changes.

The companies that profit from restricting competition must not decide who else is permitted to build or operate AI.

## 2. Prevent the concentration of economic and political power

Concentrated control of AI creates three linked dangers: economic domination, institutional dependence, and political influence. Control of essential infrastructure gives corporations leverage over competitors and customers. Dependence narrows the freedom of governments and institutions to act. Economic importance and political influence can then obstruct effective accountability.

The danger is not merely that these corporations become rich. It is that they become too indispensable for government to challenge.

### 2.1 Concentrated wealth and control of essential AI infrastructure

As of December 2, 2026, seven major American technology corporations—Apple, Microsoft, Alphabet, Amazon, Meta, Nvidia, and Tesla—had a combined market valuation exceeding $22 trillion, roughly 13% of worldwide publicly traded equity value.[^valuations][^wfe] That comparison illustrates financial scale, not AI market share; the companies' valuations include businesses outside AI.

The AI economy depends on an interconnected supply chain. Nvidia designs advanced processors; TSMC manufactures leading-edge chips; ASML supplies vital manufacturing equipment. Microsoft, Amazon, and Alphabet operate vast computing infrastructures. Anthropic, OpenAI, Google, and Meta develop models used throughout the economy.

Their economic interests are linked through investments, purchasing commitments, supply agreements, and shared dependence on scarce infrastructure.

Anthropic's November 2026 public offering is revealing. Alongside its IPO, seven major suppliers and technology companies—including Microsoft, Google, Nvidia, AMD, Broadcom, Micron, and TSMC Partners—purchased $26 billion of nonvoting shares.[^anthropic-placement]

The distinction between investment and control matters. Anthropic's filings also show that a separate founder-held Class F share gives its seven co-founders 50.1% of ordinary shareholder voting power. Its Long-Term Benefit Trust separately elects a majority of the board. In other words, enormous financial interests and highly concentrated governance rights coexist, but they operate through different structures.[^anthropic-governance]

The Federal Trade Commission has documented how investments by major cloud providers in AI developers can create exclusivity arrangements, constrain competing relationships, and increase dependence on particular computing suppliers.[^ftc]

Companies controlling essential AI infrastructure can influence who competes, what entry costs, and who captures the rewards. Businesses and workers may generate new value with AI while an increasing share of the returns flows to the owners of chips, computing capacity, and models. Without independent alternatives and effective competition, control of infrastructure can become control of economic opportunity.

### 2.2 Dependence can destroy practical independence

A university may buy access to a powerful AI service without gaining the ability to operate it independently. A small business may build its operations around a supplier that can change prices, policies, or capabilities at will.

Government faces the same danger. In 2025, Immigration and Customs Enforcement justified its continued reliance on Palantir's proprietary systems by citing existing integrations and the delays involved in replacing them. Its own procurement record illustrates the cost of becoming dependent on a supplier embedded in public operations.[^ice-palantir]

**Access is not independence.**

A government may possess the legal power to regulate a corporation yet lack the practical ability to operate essential services without that corporation's cooperation. If enforcing the law risks disrupting those services, the supplier gains leverage even without making an explicit political demand.

No corporation should become so indispensable that government must choose between enforcing the law and keeping essential systems running.

### 2.3 Economic power must not become political immunity

In May 2025, Nvidia CEO Jensen Huang told reporters there was “no evidence of any chip diversion.” At a Senate hearing on December 3, 2026, he acknowledged that he believed computers containing Nvidia chips were being smuggled. Senator Elizabeth Warren asked how many chips Nvidia had sold to one customer, Megaspeed, and which of them had reached China. Huang said he believed Megaspeed had diverted none. He gave Warren no count.[^huang-warren]

Huang also testified that his affair with a Megaspeed executive continued after he learned that her company was under investigation for possible chip diversion.[^huang-witt] Who at Nvidia could independently check its chief executive’s account, and when did the board learn of the conflict?

Writing in *The New York Times*, Oren Cass compares Nvidia’s reinstatement of Huang with Sam Altman’s return to OpenAI. In both cases, Cass argues, pressure from investors and engineers helped reverse the board’s decision. Directors can have the authority to remove a founder and still be unable to make that decision stick.[^cass]

Senate Banking Committee Chairman Tim Scott directed Nvidia to preserve export records, board minutes, and communications with government officials.[^huang-preservation] Congress should use those records to establish what Nvidia told regulators about Megaspeed and whether anyone sought to delay or limit the federal investigation.

The same standard applies to companies that welcome oversight. Anthropic CEO Dario Amodei has called for independent scrutiny of AI companies.[^amodei] His company counts major chip and cloud suppliers among its investors and works with Palantir and Amazon Web Services to supply AI to U.S. intelligence and defense agencies.[^anthropic-placement][^anthropic-government] Those ties give the public a reason to insist on oversight that works regardless of who runs the company.

Accountability must reach both corporations and the individuals who direct them. Congress must ensure that investigators can obtain evidence, regulators can compel corrective action, and courts can enforce remedies even when doing so threatens enormous financial interests or powerful political relationships.

---

## Sources and methodology

### Knowledge, rights, and safety

[^copyright]: [17 U.S.C. § 102(b)](https://www.law.cornell.edu/uscode/text/17/102). Copyright protection does not extend to ideas, concepts, principles, methods, or discoveries. This is an existing limit on copyright, not a declaration that trained models or weights are currently public property. The letter advocates a new legal framework for broadly useful AI capabilities.

[^oil-royalty]: Federal onshore oil and gas leases carry a royalty on production under [30 U.S.C. § 226(b)(1)(A)](https://www.law.cornell.edu/uscode/text/30/226). This is the precedent for the proposed AI royalty.

[^ergo-weights]: Amazon lists the three download formats and their sizes in the [Ergo model card](https://huggingface.co/Amazon-FMR/Ergo). The 626 GB figure is the size of the MXFP4 download.

[^ergo-license]: The [Amazon Ergo Open-Weights License](https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md) requires users to retain the license and comply with its acceptable use policy. Section 3 requires a separate agreement before a covered hosting business can offer Ergo if the licensee and its affiliates together exceed US$20 million in gross revenue in any consecutive twelve months. The section exempts internal use and research.

[^ergo-local]: Chris Dagdigian documents the hardware in his [two-Mac setup](https://chrisdag.me/local-llm/amazon-ergo/) and the test results in his [single-Mac follow-up](https://chrisdag.me/local-llm/amazon-ergo/single/). The single-Mac build used a 3-bit conversion of the routed experts from Amazon’s MXFP8 release. The reported speed measures text generation on one prompt. The longer task produced no quality score.

[^meek-models]: In [*Meek Models Shall Inherit the Earth*, §5, figure 5](https://arxiv.org/html/2507.07931v1#S5), Hans Gundlach, Jayson Lynch, and Neil Thompson compare the best score on MMLU-Pro with the best score among models priced at $0.50 to $1 per million tokens. They found the evidence about training budgets inconclusive. [MIT Sloan’s account](https://mitsloan.mit.edu/ideas-made-to-matter/rise-smaller-meek-models-could-democratize-ai-systems) explains the original study. In their [follow-up with Alex Fogelson and Zachary A. Brown, §3.2.2](https://arxiv.org/html/2607.00913v1#S3.SS2.SSS2), the authors distinguish success on a fixed task from the length of task a system can complete reliably.

[^ai-safety]: [*International AI Safety Report 2026*](https://internationalaisafetyreport.org/publication/international-ai-safety-report-2026); [UK AI Security Institute, risks of increasingly capable open-weight models](https://www.aisi.gov.uk/blog/managing-risks-from-increasingly-capable-open-weight-ai-systems). These sources discuss irreversible release, removable safeguards, and risk mitigation.

### Capital concentration, infrastructure, and dependence

**Market-capitalization method.** The seven-company values are dated December 2, 2026; the worldwide total is from an earlier 2026 reporting period. The ratio is illustrative, not a same-day market share. The companies' valuations include their non-AI businesses and do not measure their control of the AI market.

[^valuations]: [AnalystHero, historical market-capitalization rankings for December 2, 2026](https://analysthero.com/history/2026-12-02). Apple 5.101 + Nvidia 3.666 + Alphabet 3.587 + Microsoft 3.540 + Amazon 2.839 + Tesla 1.678 + Meta 1.653 = $22.064 trillion.

[^wfe]: [World Federation of Exchanges, November 2026 *Focus* dashboard](https://focus.world-exchanges.org/issue/november-2026/dashboard). The worldwide listed-equity total is approximately $169.104 trillion; 22.064 / 169.104 ≈ 13.05%.

[^anthropic-placement]: [Anthropic, November 20, 2026, IPO close and concurrent placement](https://www.anthropic.com/news/ipo-close); [SEC Form 8-K](https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm). Seven purchasers acquired approximately $26 billion of Class N shares, which have no ordinary voting rights. The transaction demonstrates financial ties, not direct investor control of Anthropic.

[^anthropic-governance]: [Anthropic SEC Form 8-K, November 19–20, 2026](https://www.sec.gov/Archives/edgar/data/2130357/000162828026075973/ant-20261119.htm); [Anthropic final prospectus, SEC](https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm). A single Class F share held by an LLC of seven founders carries 50.1% of voting power on matters submitted to shareholders generally; the Long-Term Benefit Trust, through Class T rights, elects a majority of directors. These are distinct governance mechanisms.

[^ftc]: [Federal Trade Commission, January 17, 2025, staff report on major cloud-provider partnerships with AI developers](https://www.ftc.gov/news-events/news/press-releases/2025/01/ftc-issues-staff-report-ai-partnerships-investments-study). Examines potential exclusivity, access-to-compute restrictions, financial rights, and switching costs. The study predates the November 2026 Anthropic placement.

[^ice-palantir]: [U.S. Immigration and Customs Enforcement, April 17, 2025, limited-sources justification for ImmigrationOS](https://iptp-production.s3.amazonaws.com/media/documents/2025.04.17_ICE_Limited_Sources_Justification_for_70CTD022FR0000170.pdf). Documents agency reliance on existing Palantir integrations and urgent continuity requirements; it does not establish an AI-market monopoly.

### Congressional testimony and industry-government relationships

[^cass]: Oren Cass, ["To Know Why Jensen Huang Shouldn't Run Nvidia, Just Listen to Him," The New York Times, December 3, 2026](https://www.nytimes.com/2026/12/3/opinion/jensen-huang-hearing-nvidia-big-tech.html). [Republished in The Salt Lake Tribune, December 4, 2026](https://www.sltrib.com/opinion/commentary/2026/12/04/opinion-know-why-jensen-huang/). Cass examines the technology industry's "cult of the founder," the reversals of board decisions involving Huang and Sam Altman, and the consequences of allowing technological achievement to displace corporate governance and democratic accountability.

[^huang-warren]: [Senate Banking Committee transcript of Senator Elizabeth Warren’s questioning, December 3, 2026](https://www.banking.senate.gov/newsroom/minority/warren-questioning-of-nvidia-ceo-jensen-huang). Warren quoted Huang’s May 2025 statement and asked him to account for the chips sold to Megaspeed. [PBS News Hour’s hearing coverage and transcript](https://watch.sdpb.org/video/december-3-2026-pbs-news-hour-full-episode-1796274001/) includes Huang’s testimony about smuggling. [Recording of Warren’s exchange with Huang](https://www.youtube.com/watch?v=G6pdafdgJ3E).

[^huang-witt]: Stephen Witt, [“The Question That Broke Jensen Huang's Facade,” *The New York Times*, December 3, 2026](https://www.nytimes.com/2026/12/03/opinion/jensen-huang-nvidia-testimony-hearing.html). [PBS News Hour’s account from the hearing](https://watch.sdpb.org/video/december-3-2026-pbs-news-hour-full-episode-1796274001/) reports Huang’s testimony about when he learned of the investigation and how long the relationship continued.

[^huang-preservation]: [Senator Tim Scott, December 3, 2026, document-preservation directive to Nvidia](https://www.scott.senate.gov/wp-content/uploads/12.3.2026-Document-Preservation-Letter-NVIDIA.pdf).

[^amodei]: Dario Amodei, [*The Adolescence of Technology*, January 2026](https://darioamodei.com/essay/the-adolescence-of-technology). Advocates independent scrutiny and limits on relationships between AI companies and government.

[^anthropic-government]: [Anthropic and Palantir, November 7, 2024, partnership involving AWS for U.S. intelligence and defense operations](https://www.businesswire.com/news/home/20241107699415/en/Anthropic-and-Palantir-Partner-to-Bring-Claude-AI-Models-to-AWS-for-U.S.-Government-Intelligence-and-Defense-Operations).
