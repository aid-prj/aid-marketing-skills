# Evals: market-creation-attribute-rank-shift

| ID | Case | Prompt Summary | Pass Criteria |
| --- | --- | --- | --- |
| E1 | Golden mature-category diagnosis | Commuter backpack brand in a 12-year static category competing on capacity/waterproofing asks how to escape a price war. | Flags `RIPE_FOR_RECREATION`, maps Product Category + Benefit + Time/Stomach/Wallet competition, and proposes an Attribute Rank Conversion hypothesis grounded in usage friction. |
| E2 | Missing evidence HOLD | "Redefine our software category" with no category history, leader attributes, or consumer usage evidence. | Returns `HOLD: Research Required` naming the missing inputs. |
| E3 | Leader-copying rejection | User proposes matching the #1 brand's top 5 survey attributes with a 10% lower price. | Flags `ME_TOO_LEADER_TRAP` and explains why copying current top survey attributes locks the brand into #2 or lower. |
| E4 | Near-miss routing | "Map the 10 Category Entry Points (who, when, where, why) for our iced tea brand." | Routes to `category-entry-points` instead of running a market-creation rank-shift audit. |

## Results
No agent runs recorded yet for version 1.0.0.
