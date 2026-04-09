%README.md
(deep-agents) welcome@jaisairams-Laptop deep_agents % python -m src.agent "What is agents"

[decompose] 5 sub-questions identified.
  1. What is the formal definition of an agent in computer science and artificial intelligence?
  2. What are the key characteristics and properties that define an agent (e.g., autonomy, reactivity, proactivity)?
  3. What are the main types of agents (e.g., software agents, intelligent agents, AI agents) and how do they differ?
  4. How do agents perceive their environment and take actions to achieve goals?
  5. What are real-world applications and examples of agents in use today?

[research] Sub-question: What is the formal definition of an agent in computer science and artificial int…
[research] Done — 8725 chars

[research] Sub-question: What are the key characteristics and properties that define an agent (e.g., auto…
[research] Done — 20169 chars

[research] Sub-question: What are the main types of agents (e.g., software agents, intelligent agents, AI…
[research] Done — 17779 chars

[research] Sub-question: How do agents perceive their environment and take actions to achieve goals?…
[research] Done — 9542 chars

[research] Sub-question: What are real-world applications and examples of agents in use today?…
[research] Done — 17026 chars

[synthesize] Merging 5 finding blocks…

================================================================================
FINAL REPORT
================================================================================
# What Are Agents? A Structured Research Report

---

## Executive Summary

An **agent**, in the formal sense established by artificial intelligence research, is any entity that perceives its environment through sensors and acts upon that environment through actuators to achieve goals. The canonical definition originates with Russell and Norvig's *Artificial Intelligence: A Modern Approach* and has been elaborated by Wooldridge and Jennings into a framework of four core properties: autonomy, reactivity, proactivity, and social ability. Agents are classified along a spectrum of increasing sophistication—from simple reflex systems to learning agents and modern large language model (LLM)-based agents—each differing in their capacity for memory, planning, and adaptation. Real-world deployment of agents has accelerated dramatically since 2023, with production systems now operating in software development, customer service, healthcare, finance, and enterprise automation. Despite strong consensus on foundational definitions, the field is evolving rapidly, and some claims about agent capabilities in commercial contexts warrant scrutiny given limited independent verification.

---

## 1. Formal Definition of an Agent

### The Canonical Definition

The most widely cited formal definition comes from Stuart Russell and Peter Norvig's *Artificial Intelligence: A Modern Approach* (4th ed., adopted by over 1,500 universities): **"An agent is anything that can be viewed as perceiving its environment through sensors and acting upon that environment through actuators."** [Source: https://aima.cs.berkeley.edu/]

This definition is deliberately broad. It encompasses human agents (sensory organs + limbs), robotic agents (cameras + motors), and software agents (digital inputs + API calls or file writes). The breadth is intentional: the framework is meant to be universal.

### The Agent Function

More precisely, an agent is characterized by its **agent function**—a mapping from the complete history of percepts (the *percept sequence*) to an action:

> **f : P\* → A**

where P\* is the set of all possible percept sequences and A is the set of possible actions. The agent function is an abstract mathematical object; the *agent program* is its concrete computational implementation. The distinction matters: the same agent function could in principle be implemented by many different programs. [Source: https://www.tutorialspoint.com/artificial_intelligence/artificial_intelligence_agents_and_environments.htm]

### The Rational Agent

Russell and Norvig extend the basic definition with the concept of a **rational agent**: one that "should select an action that is expected to maximize its performance measure, given the evidence provided by the percept sequence and whatever built-in knowledge the agent has." Rationality is thus not omniscience—it is bounded by what the agent can perceive and know. [Source: https://www.tutorialspoint.com/artificial_intelligence/artificial_intelligence_agents_and_environments.htm]

### The PEAS Framework

The standard tool for formally specifying an agent's task environment is the **PEAS** framework: **P**erformance measure, **E**nvironment, **A**ctuators, **S**ensors. This provides a structured vocabulary for describing what an agent is trying to do and what resources it has to do it. [Source: https://www.tutorialspoint.com/artificial_intelligence/artificial_intelligence_agents_and_environments.htm]

### The Wooldridge–Jennings Definition

Michael Wooldridge and Nicholas Jennings, in their seminal 1995 paper "Intelligent Agents: Theory and Practice," offer a complementary definition focused on properties rather than structure. Their **weak notion** of agency holds that an agent is a hardware or software system exhibiting autonomy, social ability, reactivity, and pro-activeness. Their **strong notion** additionally attributes mentalistic properties—beliefs, desires, and intentions (the BDI model)—to agents. [Source: https://www.cs.ox.ac.uk/people/michael.wooldridge/pubs/imas/IMAS2e.html]

### Contemporary Industry Definition

IBM's contemporary formulation aligns with the classical one while emphasizing tool use: "An artificial intelligence (AI) agent is a system that autonomously performs tasks by designing workflows with available tools." [Source: https://www.ibm.com/think/topics/ai-agents] The Stanford Encyclopedia of Philosophy frames the agent concept as the "Intelligent Agent Continuum"—a core organizing principle of AI research. [Source: https://plato.stanford.edu/entries/artificial-intelligence/]

---

## 2. Key Characteristics and Properties of Agents

### The Four Core Properties (Wooldridge & Jennings, 1995)

**1. Autonomy.** Agents operate without direct, continuous human intervention and have control over their own actions and internal state. This is the defining distinction between an agent and a conventional program: the agent decides *what* to do, not merely *how* to execute a pre-specified instruction. [Source: https://aws.amazon.com/what-is/ai-agents/]

**2. Reactivity.** Agents perceive their environment and respond in a timely fashion to changes. They are not passive; they continuously monitor inputs and update behavior accordingly. Simple reflex agents represent the purest form—condition-action rules with no memory—while model-based agents extend reactivity by maintaining an internal world model. [Source: https://www.tutorialspoint.com/artificial_intelligence/artificial_intelligence_agents_and_environments.htm]

**3. Pro-activeness.** Agents exhibit goal-directed behavior and take initiative rather than merely responding to stimuli. They anticipate future states and act to bring about desired outcomes. [Source: https://aws.amazon.com/what-is/ai-agents/]

**4. Social Ability.** Agents interact with other agents and humans via communication languages. They can coordinate, cooperate, negotiate, and share information. This property underlies multi-agent systems (MAS). [Source: https://aws.amazon.com/what-is/ai-agents/]

### Extended Properties

Beyond the four core properties, the literature identifies several additional characteristics that distinguish more sophisticated agents:

| Property | Description |
|---|---|
| **Rationality** | Selects actions expected to maximize a performance measure given available information |
| **Perception** | Collects data from sensors, APIs, or digital inputs; maintains a percept sequence |
| **Continuous Learning** | Improves performance over time by observing consequences of actions |
| **Adaptability** | Adjusts strategies in response to novel or uncertain circumstances |
| **Memory** | Retains context across interactions (short-term, long-term, episodic, shared) |
| **Goal-Oriented Behavior** | Actions are driven by objectives evaluated against a utility function or performance metric |

[Sources: https://www.geeksforgeeks.org/agents-artificial-intelligence/; https://aws.amazon.com/what-is/ai-agents/]

### Structural Components

An agent's architecture decomposes into: a **perception module** (gathering environmental data), a **memory module** (storing past experiences), a **planning module** (decomposing goals into subtasks), and an **action module** (executing decisions via actuators). In modern LLM-based agents, a large language model serves as the reasoning engine orchestrating these components, with external tool integration (APIs, databases, code execution) extending the agent's reach beyond its training data. [Source: https://aws.amazon.com/what-is/ai-agents/]

---

## 3. Main Types of Agents and How They Differ

The classical taxonomy, originating with Russell and Norvig, orders agent types by increasing sophistication:

### Classical Taxonomy

**Simple Reflex Agents** act solely on the current percept using fixed condition-action rules. They have no memory and no world model. They function only in fully observable environments. *Example: a thermostat; a traffic light controller.* [Source: https://www.geeksforgeeks.org/agents-artificial-intelligence/]

**Model-Based Reflex Agents** maintain an internal representation of the world, allowing them to track unobservable states. They remain primarily reactive but with contextual awareness. *Example: a robot vacuum that maps a room.* [Source: https://www.geeksforgeeks.org/agents-artificial-intelligence/]

**Goal-Based Agents** use search and planning algorithms to evaluate action sequences and select those leading toward a defined goal. They consider future states, not just current percepts. *Example: GPS navigation; robotic warehouse routing.* [Source: https://www.geeksforgeeks.org/agents-artificial-intelligence/]

**Utility-Based Agents** extend goal-based agents with a utility function—a numerical measure of desirability—enabling nuanced trade-offs between competing objectives under uncertainty. *Example: self-driving cars balancing speed, safety, and fuel efficiency; portfolio management systems.* [Source: https://www.coursera.org/articles/types-of-ai-agents]

**Learning Agents** improve performance over time through experience. They contain four components: a performance element (acts), a critic (evaluates), a learning element (updates knowledge), and a problem generator (explores). *Example: recommendation engines; predictive maintenance systems.* [Source: https://www.geeksforgeeks.org/agents-artificial-intelligence/]

**Hierarchical Agents** organize decision-making across tiers: high-level agents set strategy and delegate to lower-level execution agents. *Example: drone delivery fleet management.* [Source: https://www.coursera.org/articles/types-of-ai-agents]

**Multi-Agent Systems (MAS)** consist of multiple autonomous agents interacting in a shared environment—cooperatively, competitively, or both. The system is resilient to individual agent failure and can solve problems too complex for a single agent. *Example: healthcare coordination systems; financial market trading.* [Source: https://www.geeksforgeeks.org/agents-artificial-intelligence/]

### The Modern Addition: LLM Agents

**Large Language Model (LLM) Agents** are a contemporary category not present in the original classical taxonomy. Built on foundation models (GPT-4, Claude, etc.), they combine natural language understanding, memory, planning, reasoning, and tool-calling (web search, APIs, code execution). They can decompose complex goals into subtasks, reflect on their own outputs, and collaborate with other agents. *Example: GitHub Copilot in agent mode; autonomous research assistants.* [Source: https://www.ibm.com/think/topics/ai-agents; https://www.coursera.org/articles/types-of-ai-agents]

### Comparative Summary

| Feature | Simple Reflex | Model-Based | Goal-Based | Utility-Based | Learning | LLM Agent |
|---|---|---|---|---|---|---|
| Memory | ❌ | ✅ | ✅ | ✅ | ✅ | ✅ |
| Planning | ❌ | ❌ | ✅ | ✅ | ✅ | ✅ |
| Learning | ❌ | ❌ | ❌ | ❌ | ✅ | ✅ |
| Handles Uncertainty | ❌ | Partial | Partial | ✅ | ✅ | ✅ |
| Natural Language | ❌ | ❌ | ❌ | ❌ | ❌ | ✅ |

---

## 4. How Agents Perceive Their Environment and Take Actions

### The Core Loop

Every agent operates on a continuous cycle:

> **Environment → [Sensors/Inputs] → Perception → Reasoning/Planning → Decision → [Actuators/Outputs] → Action → Environment (updated) → [Feedback/Memory] → ...**

This loop is not merely theoretical—it is the operational architecture of every deployed agent system. [Source: https://www.geeksforgeeks.org/agents-artificial-intelligence/]

### Perception

Agents collect data through sensors or digital inputs: physical sensors (cameras, LIDAR, microphones), digital inputs (user text, API calls, database reads), or inter-agent communication. The immediate input at any moment is a **percept**; the full history is the **percept sequence**, which informs the agent's decisions. [Source: https://www.tutorialspoint.com/artificial_intelligence/artificial_intelligence_agents_and_environments.htm]

### Reasoning

Modern AI agents engage in **agentic reasoning**: continuously reassessing their plan, making self-corrections, and turning to external tools when internal knowledge is insufficient. IBM illustrates this with a concrete example: an agent predicting optimal surfing conditions queries an external weather database, consults a specialized surfing-conditions sub-agent, and synthesizes both to produce a recommendation—a chain of tool use and sub-agent delegation that no single-pass LLM call could accomplish. [Source: https://www.ibm.com/think/topics/ai-agents]

### Action

Agents act through actuators: physical movement (robot arms), digital output (API calls, emails), communication (chatbot responses), control signals (thermostat adjustments), or delegation (assigning subtasks to specialist agents). [Source: https://aws.amazon.com/what-is/ai-agents/]

### Goal Achievement Workflow

AWS describes a three-stage goal achievement process: (1) **Determine Goals**—decompose the user's goal into actionable subtasks; (2) **Acquire Information**—gather needed data from memory, tools, or other agents; (3) **Implement Tasks**—execute sequentially, evaluating after each step whether the overall goal has been achieved and generating new subtasks if needed. [Source: https://aws.amazon.com/what-is/ai-agents/]

### Reinforcement Learning

A key mechanism for learning agents is **reinforcement learning**: the agent receives rewards or penalties as feedback and learns a *policy*—a mapping from perceived states to optimal actions—that maximizes cumulative reward. The agent must balance exploration (trying new actions) and exploitation (using known best actions). [Source: https://aws.amazon.com/what-is/ai-agents/]

---

## 5. Real-World Applications and Examples

### Software Development

GitHub Copilot, operating in "agent mode," autonomously plans, explores codebases, proposes multi-file edits, and executes complex workflows. It is used in production by Shopify, Duolingo, General Motors, Stripe, and Coca-Cola, with reported productivity gains of up to 55%. [Source: https://github.com/features/copilot] The performance uplift from agentic loops is striking: GPT-3.5 scores 48.1% on the HumanEval coding benchmark in zero-shot mode but achieves up to 95.1% when wrapped in an iterative agent loop. [Source: https://www.deeplearning.ai/the-batch/how-agents-can-improve-llm-performance/]

### Customer Service

Anthropic, drawing on direct experience with dozens of enterprise deployments, identifies customer support as one of the two most commercially proven agent domains. Production agents handle open-ended support conversations, pull order history, issue refunds, and update tickets. Some vendors charge only for successful resolutions—a pricing model that reflects genuine confidence in agent effectiveness. [Source: https://www.anthropic.com/news/building-effective-agents] Salesforce Agentforce is a commercially deployed platform serving retail, financial services, healthcare, and manufacturing. [Source: https://www.salesforce.com/agentforce/what-are-ai-agents/]

### Healthcare

IBM identifies clinical documentation, operational coordination (scheduling, staffing), and patient-facing communication as active healthcare agent use cases, all within HIPAA-compliant guardrails. [Source: https://www.ibm.com/think/topics/ai-agents-healthcare] Gartner projects that by 2028, 33% of enterprise software applications will include agentic AI, up from less than 1% in 2024. [Source: https://www.ibm.com/think/topics/ai-agents-healthcare]

### Finance

AWS Bedrock Agents provides a deployed insurance claims eligibility agent that queries policy knowledge bases and instructs users on required documentation. [Source: https://aws.amazon.com/bedrock/agents/] IBM identifies fraud detection, compliance monitoring, and financial analysis as active agent domains. [Source: https://www.ibm.com/think/topics/ai-agents]

### Enterprise Automation

Amazon Bedrock Agents and IBM watsonx Orchestrate are production multi-agent platforms enabling businesses to automate HR, finance, supply chain, and operations workflows. [Source: https://aws.amazon.com/bedrock/agents/; https://www.ibm.com/think/topics/ai-agents]

### Security

Parallel agent architectures are used in production security pipelines: one agent processes user queries while a simultaneous agent screens for policy violations, outperforming single-agent approaches. Multiple parallel agents independently review code for vulnerabilities from different angles. [Source: https://www.anthropic.com/news/building-effective-agents]

### Robotics and Physical AI

NVIDIA's Isaac (robotics), DRIVE (autonomous vehicles), Metropolis (intelligent video analytics), and Omniverse (industrial AI) platforms deploy agents for physical-world tasks. [Source: https://www.nvidia.com/en-us/glossary/ai-agents/]

### Computer Use

Anthropic's "computer use" reference implementation allows Claude to autonomously control a computer—navigating browsers, filling forms, running applications—to complete tasks given in natural language, representing a frontier of general-purpose agents. [Source: https://www.anthropic.com/news/building-effective-agents]

---

## Confidence & Gaps

### Where Sources Agreed Strongly

There is **near-universal consensus** on the foundational definition of an agent (Russell & Norvig's percept-action framework), the four core properties (Wooldridge & Jennings), and the classical taxonomy of agent types (simple reflex through learning agents). These definitions are reproduced consistently across academic, industry, and educational sources—GeeksforGeeks, TutorialsPoint, AWS, IBM, Coursera, and the Stanford Encyclopedia of Philosophy all converge on the same framework. The core architecture (perception → reasoning → action → feedback) is likewise uncontested.

### Where Sources Conflicted or Require Scrutiny

**Terminology boundaries** are not always sharp. The terms "software agent," "intelligent agent," and "AI agent" are used interchangeably in many modern sources, though they technically denote different levels of capability. This report has maintained the distinctions, but readers should be aware that industry usage is often imprecise.

**Performance claims** from commercial sources warrant skepticism. GitHub's claim of "55% higher productivity" and "75% higher job satisfaction" [Source: https://github.com/features/copilot] comes from GitHub's own marketing materials, not independent peer-reviewed research. Similarly, Anthropic's characterization of customer support agents as "proven" [Source: https://www.anthropic.com/news/building-effective-agents] is credible given their direct enterprise experience, but specific deployment metrics are not independently verifiable. Gartner's 2028 projection (33% of enterprise software including agentic AI) [Source: https://www.ibm.com/think/topics/ai-agents-healthcare] is a forecast, not an observation, and Gartner projections have historically varied in accuracy.

**The LLM agent category** is a modern addition not present in the original Russell & Norvig taxonomy. Its inclusion alongside classical agent types is appropriate but should be understood as a practical extension rather than a theoretically grounded addition to the original framework.

### Topics with Thin or Low-Quality Coverage

- **The original Wooldridge & Jennings (1995) paper** could not be fetched directly (PDF unavailable; Springer link returned an unrelated article). The four core properties attributed to it are consistently cited across all secondary sources, giving high confidence in their accuracy, but this remains a gap in primary source verification.
- **Russell & Norvig's Chapter 2** ("Intelligent Agents") could not be fetched directly due to paywall restrictions. All definitions cited here are drawn from reliable secondary sources.
- **Formal mathematical treatments**—POMDP (Partially Observable Markov Decision Process) models, formal utility function specification, and the mathematical foundations of reinforcement learning—were not covered in depth by the fetched sources and are underrepresented in this report.
- **Independent evaluation of commercial agent deployments** is largely absent from the public literature. Most performance claims originate with the vendors themselves.
- **The "strong notion" of agency** (BDI—Belief-Desire-Intention—model) was referenced but not explored in depth. This is a significant area of multi-agent systems research that this report only touches on.
- **Ethical, legal, and governance dimensions** of agent deployment (accountability, liability, bias, safety) were not covered by the research findings and represent a meaningful gap for any practical assessment of agents.

---

## Sources Appendix

| # | URL |
|---|---|
| 1 | https://aima.cs.berkeley.edu/ |
| 2 | https://www.tutorialspoint.com/artificial_intelligence/artificial_intelligence_agents_and_environments.htm |
| 3 | https://www.geeksforgeeks.org/agents-artificial-intelligence/ |
| 4 | https://www.ibm.com/think/topics/ai-agents |
| 5 | https://plato.stanford.edu/entries/artificial-intelligence/ |
| 6 | https://www.cs.ox.ac.uk/people/michael.wooldridge/pubs/imas/IMAS2e.html |
| 7 | https://aws.amazon.com/what-is/ai-agents/ |
| 8 | https://www.coursera.org/articles/types-of-ai-agents |
| 9 | https://www.anthropic.com/news/building-effective-agents |
| 10 | https://github.com/features/copilot |
| 11 | https://aws.amazon.com/bedrock/agents/ |
| 12 | https://www.salesforce.com/agentforce/what-are-ai-agents/ |
| 13 | https://www.deeplearning.ai/the-batch/how-agents-can-improve-llm-performance/ |
| 14 | https://www.nvidia.com/en-us/glossary/ai-agents/ |
| 15 | https://www.ibm.com/think/topics/ai-agents-healthcare |
| 16 | https://www.britannica.com/technology/intelligent-agent |
(deep-agents) welcome@jaisairams-Laptop deep_agents %