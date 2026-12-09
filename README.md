<div align="center">

# Interactive Urban Space Design Using Procedural Modeling

</div>

---

### ANNOTATION
> [!NOTE]
> This thesis explores the integration of automated procedural modeling into the domain of 3D building generation, aiming to enhance user control and interactivity in procedural design workflows. By leveraging a differentiable representation of procedural models, it enables real-time inverse design, allowing users to modify building geometry directly—such as adjusting height or floor count—which automatically updates the underlying parameters. The system supports intuitive interfaces like sliders and spatial handles, making procedural modeling accessible to non-experts while simultaneously preserving the flexibility and scalability of rule-based generation.

### GOAL
> [!TIP]
> By leveraging a differentiable representation of procedural models, it enables real-time inverse design, allowing users to modify building geometry directly—such as adjusting height or floor count—which automatically updates the underlying parameters. The system supports intuitive interfaces like sliders and spatial handles, making procedural modeling accessible to non-experts while simultaneously preserving the flexibility and scalability of rule-based generation.

---

### OVERLEAF THESIS LINK
[**Click here for the Overleaf project↗**](https://www.overleaf.com/read/jgrktdtfncch#efbeee)


---

### DEVELOPMENT CALENDAR

### WEEKLY LOG

<details open>
<summary><b>May 4 - May 10:</b></summary>

*   **Results of the week:** Prepped remaining materials for presentation.
*   **Aside:** Implementing split proving more difficult than anticipated. 
*   **To Do:**
    1.  Implement and test split, extrude and extract rules
    2.  Test said rules, hopefully before presentation
</details>

<details>
<summary><b>Apr 27 - May 5:</b></summary>

*   **Results of the week:** Minimal, on account of other both work and school-related duties.
*   **To Do:**
    1.  Implement and test split, extrude and extract rules
    2.  Test said rules, hopefully before presentation
</details>

<details>
<summary><b>Apr 20 - Apr 26:</b></summary>

*   **Results of the week:** Following consultation with supervisor opted for scope-based approach.
*   **Designed structure of prototype in unity:** Defined first rules, as well as data objects needed for calculations.
*   **To Do:**
    1.  Implement and test split, extrude and extract rules
    2.  Test said rules, hopefully before presentation
</details>

<details>
<summary><b>Apr 13 - Apr 19:</b></summary>

*   **Read:** [Local Editing of Procedural Models](https://www.peterwonka.net/Publications/pdfs/2019.EG.Lipp.LocalEditingProceduralModels.pdf) (Wonka/Lipp)
*   **Research:** Looked into **Half-Edge structures** for mesh manipulation.
*   **Presentation Prep:** Selected articles for May:
    1.  CGA Shape Grammar
    2.  Local Editing of Procedural Models
*   **To Do:**
    1. Think real hard about the implementation
    2. Consult with thesis supervisor
</details>

<details>
<summary><b>Apr 06 - Apr 12:</b></summary>

*   **Read & Processed:**
    *   *Chen et al.:* Hierarchical Co-generation of Parcels and Streets.
    *   *Steinberger et al.:* On-the-fly GPU City Generation.
    *   [Dendritic Patterns](https://www.cs.purdue.edu/cgvlab/www/resources/papers/Gaillard-2019-Dendry_A_Procedural_Model_for_Dendritic_Patterns.pdf) (Gaillard) — *Interesting, but niche.*
    *   [Inverse Procedural Modelling of Trees](https://www.researchgate.net/publication/261030585_Inverse_Procedural_Modelling_of_Trees) — *First encounter with inverse concepts.*
*   **Backlog / "Maybe" List:**
    *   [AI-based modeling](https://arxiv.org/pdf/2505.04051) | [CNN Photo2Building](https://inria.hal.science/hal-01810207/file/photo2building.pdf) | [Procedural Windows](https://leiy.cc/publications/procwin/procwin.pdf)
*   **Next Week:** Look up **MCMC Sampling** and **Half-Edge** structures.
</details>

<details>
<summary><b>Mar 30 - Apr 05:</b></summary>

*   **Read:**
    *   *Mueller et al.:* Procedural Modeling of Buildings (CGA shape) ❗
    *   *Houska et al.:* Recompose Grammars ❗
</details>

<details>
<summary><b>Mar 23 - Mar 29:</b></summary>

*   **Literature Crunch:**
    *   *G. Stiny:* Introduction to shapes and shape grammar (1980) ❗
    *   *P. Wonka:* Instant Architecture / Split Grammars ❗
</details>

<details>
<summary><b>Mar 16 - Mar 22:</b></summary>

*   **Watch:** [Procedural Mesh Generation in Unity](https://www.youtube.com/watch?v=WP-Bm65Q-1Y&list=PLFt_AvWsXl0eBW2EiBtl_sxmDtSgZBxB3) (Playlist)
    *   *Focus:* Low-level vertex/triangle manipulation.
</details>

<details>
<summary><b>Sep 21 - Sep 27:</b></summary>

*   **Results of the week:** Implemented and tested split rule as well as scope visualisation for debugging.

</details>

<details>
<summary><b>Oct 5 - Oct 11:</b></summary>

*   **Results of the week:** Implemented the extrude rule. The extrude rule extends a scope along a specified axis (XPos, XNeg, YPos, YNeg, ZPos, ZNeg) by either a fixed distance in Unity units or by scaling it. For example, setting ZPos to -3 with isRelative disabled compresses the scope by 3 units along the positive Z axis, whereas setting YPos to 2 with isRelative enabled doubles the scope’s height.
 The image below shows a scope that was first split vertically and then "extruded" along the X axis by a factor of 0.5.
 [Split then extrude example](GitHubAssets/splitThenExtrudeEditorExample.png)

</details>

<details>
<summary><b>Oct 12 - Oct 18:</b></summary>

*   **Results of the week:** Implemented rules for the scaling, rotation, translation and deletion of scopes. These rules only ever return at most one scope. Next week marks the start of development on the derivation tree and the derivation process itself.

</details>

<details>
<summary><b>Oct 19 - Oct 25 </b></summary>

*  **Results of the week:** Implemented the basic structure of the DerivationTree as well as a DerivationTreeManager, which is responsible for following the Recipe (ordered list of GrammarRules). Testing and first generated buildings to follow. Replacement of terminal Scopes with final finished geometry not yet implemented.

</details>

<details>
<summary><b>Oct 26 - Nov 1 </b></summary>

*  **Results of the week:** Finished the implementation of the DerivationTree. Reworked the Scope to clear up some duplicity between the size vector and the 4x4 matrix. Recipes can now be created and run in-editor. First buildings have been created. The simplest example created is a 4-level [Pyramid](GitHubAssets/fourStepPyramid.png). The more complex example is a heavily-simplified version of the [Bratislava Castle](GitHubAssets/bratislavaCastleRecipeResult.png). The work for next week is the "play" mode building derivation as well as step-by-step derivation.

</details>

<details>
<summary><b>Nov 2 - Nov 8</b></summary>

*  **Results of the week:** Added Editor-Style controls to play mode, added step-by-step derivation to play mode. This may be enough for a prototype for the end-of-semester check in, might do a little more programming in the next week, but should start writing the thesis itself.
</details>

<details>
<summary><b>Nov 9 - Nov 15</b></summary>

*  **Results of the week:** Added a simple UI consisting of 3 buttons, one for performing a recipe step, one to run the full recipe and one to reset the derivation. Started on the thesis itself, adjusted the number and titles of future chapters.
[UI Demonstration](GitHubAssets/FirstUI.mp4)

</details>

<details>
<summary><b>Nov 23 - Nov 29:</b></summary>

*  **Results of the week:** Started writing the theoretical background section of the thesis, renamed, removed or merged chapters for a cleaner overall structure. The theoretical background section will include information about L-systems, shape grammars, split grammars and CGA Shape in sufficient depth to support the methodology chapter.

</details>


<details>
<summary><b>Nov 30 - Dec 6:</b></summary>

*  **Results of the week:** Wrote out about 10 pages overall. This includes the remainder of the theoretical background chapter as well as the start of the methodology and research chapter.  

</details>


<details>
<summary><b>Dec 7 - Dec 13:</b></summary>

*  **Results of the week:** Finished writing to the 15 page milestone. While writing the methodology I noticed several inconsistencies within the code, such as an extrude rule creating multiple successor scopes. Additionally all rules that took a redundant list (since it usually contained only one item) as their input have been reworked. Also created presentation for deadline.

</details>

---

