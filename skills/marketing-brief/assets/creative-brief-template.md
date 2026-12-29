# Creative brief template (marketing-brief v1.2.0)

A one-page brief for commissioning one creative stimulus that moves one Perception Flow Model transition. It is a companion layout to [brief-template.md](brief-template.md): use it when a client team briefs an agency or another creative specialist on one stimulus. The field labels below are paraphrased from the creative brief format in 『ブランディングの文法』 (figure 6-2 and its notes, pp. 289 to 294). The layout is described, not reproduced.

Objective: the specialist knows exactly which perception change the stimulus must cause and is free to decide how to cause it, and both sides judge the result against a standard they signed before the work began.

Structure: a header naming the project and the brief author; nine fields, each with the objective it serves; and a footer where the agency lead and the client lead both sign and date. One brief covers one stimulus and one transition.

Briefing principle (pp. 289 to 290): state the expected result clearly, and leave the specialist free to find how to reach it. Do not prescribe the execution.

# Creative brief: <project name or ID>

Project name: <project name or ID>
Brief author: <role of the person who wrote this brief>
Brief contract: transition 1.2
Status: <draft | issued | accepted>

## 1. Purpose and role
Objective of this field: the specialist knows the change expected and where this stimulus sits in the Perception Flow Model.
<The perception or behaviour change expected, and the role of this stimulus in the flow, for example its stimulus number.>

## 2. Before perception
Objective of this field: the starting point of the change is written down, so the change can be judged.
<The audience's perception and behaviour before contact with the stimulus.>

## 3. After perception
Objective of this field: the end point of the change is written down, so the work aims at a result and not at an execution.
<The audience's perception and behaviour after contact with the stimulus.>

## 4. Insight
Objective of this field: the message has a motive to work with.
<The dominant motive that drives the audience's action. In the broad sense an insight is an unspoken truth; in a brief it is this narrower motive. Marketers develop it; audiences rarely state it themselves (pp. 291, 293). Do not paste a survey quote in its place.>

## 5. Appeal content
Objective of this field: the stimulus to be developed is named without dictating the execution.
<The perceptual stimulus this creative must deliver: usually the benefit, sometimes the reason to believe, a product variation, or the presentation of the product.>

## 6. Tone and manner
Objective of this field: expression stays consistent across touchpoints.
<The Brand Holotype Model personality, written as a person rather than as a list of adjectives (pp. 291 to 292).>

## 7. Considerations
Objective of this field: constraints are known without dictating the idea.
<Points that must be met whatever the creative idea, for example showing the package front, the launch date, or the launch area.>

## 8. Action standard and KPI
Objective of this field: the go or no-go decision after the work is presented follows a standard agreed before it.
<The measure, the bar, and the action taken at or below the bar, for example the on-air standard for a television commercial (pp. 291, 294). Where useful, tag the measure as a perception or behaviour shift, stimulus quality, or stimulus volume (p. 284).>

## 9. Schedule
Objective of this field: everyone shares the dates that matter.
<Key milestones, such as the on-air or launch date and the final approval date.>

## Approval
Objective of this footer: the brief takes effect only when both sides have signed it.
Agency lead signature: <role>
Agency signed at: <YYYY-MM-DD>
Client lead signature: <role>
Client signed at: <YYYY-MM-DD>

## No unbriefed rework
Objective of this rule: the signed brief stays the reference for judging the work.
What is written in this brief must be met. Requests not written in this brief are not added after the proposal is presented, except when an unforeseen event makes a change unavoidable. A real change goes through a revised brief that both leads sign again (p. 290).

## Checking
When this creative brief is also the chain's per-piece brief, run `scripts/check_marketing_brief.py` on the marketing brief written from [brief-template.md](brief-template.md). The checker reads the transition fields by their labels, so a creative brief that carries the labels above and the marketing brief's required sections and header can be checked directly.
