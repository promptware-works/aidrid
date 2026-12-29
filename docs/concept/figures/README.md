# Figures of the concept

The `.drawio` file is the one to edit; the images next to it are exported from it, so export a page again after changing
it. [`concept.drawio`](concept.drawio) holds all numbered figures. The 3D view `vision-3d` is drawn by the script in
[tools/diagrams/](../../../tools/diagrams/).

## Notation

The figures combine two standards. FMC (Fundamental Modeling Concepts) describes the parts of the running system, UML
describes what they do. SAP uses the same combination under the name TAM (Technical Architecture Modeling).

| Question | Type | From | Figures |
| --- | --- | --- | --- |
| which parts are there, who reads and writes what? | block diagram | FMC | 2a, 2b, 5d, 17a, 17c |
| which steps and decisions? | activity diagram | UML | 4, 5a, 5b, 5e, 6b, 7, 10a, 13, 15, 17b |
| who exchanges what, in which order? | sequence diagram | UML | 3, 5c, 5f, 6a, 9, 11a, 12b, 14 |
| which states? | state diagram | UML | 8b |
| which terms are there, and how do they belong together? | class diagram, only names and relations | UML | 16 |
| overview or example | free form, with a legend | none | 0, 8a, 10b, 11b, 12a |
| how does a customer's own process run? | business process diagram | BPMN | none; only if one is ever drawn |

**Rules:**

- **One question, one type.** Whoever draws a new figure first picks the question, then takes the type from the table.
- **The symbols are standard, completeness is not required.** What a reader cannot guess is explained in the figure.
- **The type is named** below the title of each figure, and every block diagram has a legend, because FMC is less known.
- **Say *active part*, not *agent*, for an FMC agent.** FMC calls every active part an agent; in Aidrid an agent is
  always an AI agent.
- **BPMN is only for a customer's own processes,** such as an intake. What Aidrid brings is drawn in UML, whether a
  person, an agent or the system starts it, so that all use cases read the same way.

**Why FMC for the parts:** it separates what is active (rectangle) from what only holds data (rounded). This is the core
of Aidrid: active parts that exchange everything through a passive medium. UML has no equal diagram for this.

Sources: [FMC notation reference](https://f-m-c.github.io/information/10-overview/notation_reference),
[TAM overview](https://f-m-c.github.io/information/20-tam), [C4 on notation](https://c4model.com/diagrams/notation).
