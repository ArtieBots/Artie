# Robotics References

[Research plan](./README.md)

Robotics and engineering work that could help Artie reproduce a [finding](../requirements/research/README.md).

As part of a research proposal, or as part of research work, feel free to add to this file, especially with files that are open access.

| ID | Work | Topic |
|---|---|---|
| [R1](#r1-soft-robotic-tongue) | Soft robotic tongue | Oral |
| [R2](#r2-babybot) | BabyBot: infant-like feeding and oral skills | Oral |
| [R3](#r3-human-robot-facial-coexpression) | Soft robotic face | Face |
| [R4](#r4-musculoskeletal-robots) | Motors that mimic muscles | Actuation |
| [R5](#r5-series-elastic-cable-actuator-based-on-the-hill-muscle-model) | Analysis of a muscle-like actuator | Actuation |
| [R6](#r6-a-soft-robotic-tongue-mechatronic-design-and-surface-reconstruction) | Pneumatic soft robotic tongue | Oral |

## R1: Soft robotic tongue

- **Summary:** Soft Robotic Tongue Apparatus
- **Source:** Krisdityawan et al., *Soft Robotic Tongue Mimicking English Pronunciation Movements 2 Report: Fabrication and Experimental Evaluation*. DOI [10.5220/0012207800003543](https://doi.org/10.5220/0012207800003543) (`krisdityawan-tongue`)
- **Notes:** -

## R2: BabyBot

- **Summary:** Soft Robotic Sucking/Feeding Apparatus
- **Source:** Dai et al., *BabyBot: Robot with infant-like feeding behaviours and developmental oral skills*. DOI [10.1038/s44182-025-00026-3](https://doi.org/10.1038/s44182-025-00026-3) (`dai-babybot`)
- **Notes:** This is the basis of [P1: Oral cavity](./projects/P1-oral-cavity.md). From the full text:
    - **Design.** An infant-scale oral cavity (about 25 ml; tongue 40 × 28 × 15 mm) with a hard palate, soft palate and
      larynx, and separate airway and swallowing tubes. The tongue is **pneumatic**: three chambers (anterior, posterior,
      bending) in four cast layers - Ecoflex 00-30 chambers, an Ecoflex 00-50 constraint layer and a thin PDMS surface
      film - cast in 3D-printed molds and sealed with Sil-Poxy. Three inflating and three vacuum pumps (12 V) through
      solenoid valves and L298N drivers, plus a vacuum in the mouth for suction. Sensors: a pressure sensor per chamber
      (proprioception, MPXH6115A), a piezoresistive tactile film on the hard palate (0.1-3 N), a barometric silicone gag
      sensor on the soft palate (to 1 N, 0.02 N detection limit), and a load cell for intake. An Arduino Mega runs it.
    - **What it shows.** A feeding reflex triggered by palate touch, a gag reflex that stops feeding, a peristaltic
      anterior-posterior wave, programmed suck rhythms for 1, 3 and 6 months (and arrhythmic "preterm" ones), milk
      intake compared with Taki et al. (2010), and spoon feeding of purées at 6 months.
    - **What it does not do.** It does not breathe, so there is no suck-swallow-breathe coordination, and its rhythms are
      programmed (open loop, with reflex triggers), not learned. Its "development" is reconfiguring the hardware and the
      programmed parameters by hand. F-M2 and P1's research deliverables go beyond it on both counts.
    - **Reuse.** The article is CC BY 4.0, so its text and figures can be reused with attribution. That license covers the
      article, not the design: a design described in a paper can be rebuilt from the description unless it is patented.
      No patent by the authors, EPFL or Nestlé on it turned up (Google Patents, December 2026; a filing before the
      November 2024 submission would have been published by now). No CAD, mold files or code are published; "data
      availability" is the manuscript and supplementary information only. Files would have to be requested from the
      authors (Benhui Dai, Josie Hughes; CREATE Lab, EPFL), under whatever license they choose. Funded by Nestlé.
      Not legal advice.
    - **From the supplementary information** (figures only, no extra text):
        - *Size.* The mouth module is about 85.5 × 65 mm in side view (98 mm tall with the larynx); two 18 mm palate
          sensor slots on top. Laser-cut wooden head for 0-4 months, a molded infant head for 4-6 months.
        - *Tongue.* Cast as three silicone layers (Ecoflex 00-30 upper layer with the anterior and posterior chambers;
          Ecoflex 00-50 constraint layer; Ecoflex 00-30 lower layer with a comb-shaped bending chamber), PDMS film on
          top, layers glued with silicone. Ecoflex-only and hydrogel tongues were also made. Bending needs 20-35 kPa
          (most of the motion between 30 and 35 kPa); anterior and posterior compression 2-16 kPa.
        - *Movements as chamber patterns* (+1 inflate, -1 vacuum, 0 rest). Basic peristalsis (about 3 months): anterior,
          both, posterior, rest. Enhanced (6 months+): six steps using all three chambers, with vacuum for grooving.
        - *Suck rhythm parameters* (Supp. Fig. 6), one suck unit = compression t1, suction t2, release t3, stop t4:

          | | Preterm-like ("abnormal") | 1 month | 3 months | 6 months |
          |---|---|---|---|---|
          | Compression t1 (ms) | 50-220 | 220 | 220 | 220 |
          | Vacuum (mmHg) | random | -120 | -140 | -160 |
          | Suction t2 (ms) | 100-130 | 130 | 160 | 200 |
          | Release t3 (ms) | 200-400 | 220 | 220 | 220 |
          | Stop t4 (ms) | 100-1000 | 190 | 110 | 30 |
          | Sucks per burst n1 | - | 15 | 25 | 40 |
          | Rest between bursts t5 (ms) | - | 3000 | 2000 | 1800 |
          | Bursts per minute n2 | - | 4 | 3 | 2 |

          So a suck lasts about 0.67-0.76 s (about 1.3-1.5 Hz). The pneumatics have to switch within tens of
          milliseconds, which is a useful first number for P1's control-rate requirement.
        - *Against infants* (Supp. Fig. 8, infant data from Taki et al. 2010): feeding efficiency at 1, 3 and 6 months
          was roughly 13, 16 and 17 ml/min for the robot with one nipple, against about 17, 21 and 31 ml/min for
          bottle-fed infants (read from the bar chart). With age-matched nipples the robot's trend was steeper (about 3,
          7 and 23 ml/min). Their "matches human physiology" claim rests on this trend, not a statistical test.

## R3: Human-robot facial coexpression

- **Summary:** Soft Robotic face
- **Source:** Hu et al., *Human-robot facial coexpression*. DOI [10.1126/scirobotics.adi4724](https://doi.org/10.1126/scirobotics.adi4724) (`hu-coexpression`)
- **Notes:** Cannot download, but you can read it online for free: [science.org](https://www.science.org/doi/10.1126/scirobotics.adi4724).

## R4: Musculoskeletal robots

- **Summary:** Motors that mimic muscles
- **Source:** Richter et al., *Musculoskeletal Robots: Scalability in Neural Control*. DOI [10.1109/MRA.2016.2535081](https://doi.org/10.1109/MRA.2016.2535081) (`richter-musculoskeletal`)
- **Notes:** Details: [4.1. Muscle Mod Non-CE — MyoRobotics Documentation](https://myorobotics.readthedocs.io/en/master/assembly/muscle-mod-nonce.html). Note that there is no license on this work.

## R5: Series elastic cable actuator based on the Hill muscle model

- **Summary:** Detailed analysis of a motor like that in the Musculoskeletal paper above ([R4](#r4-musculoskeletal-robots))
- **Source:** Su et al., *Design and Control of a Nonlinear Series Elastic Cable Actuator Based on the Hill Muscle Model*. DOI [10.3390/act11030068](https://doi.org/10.3390/act11030068) (`su-cable`)
- **Notes:** -

## R6: A soft robotic tongue: mechatronic design and surface reconstruction

- **Summary:** A pneumatically actuated soft robotic tongue, different from Babybot's.
- **Source:** Lu, Xu, Li et al., *A Soft Robotic Tongue—Mechatronic Design and Surface Reconstruction*. DOI [10.1109/TMECH.2017.2748606](https://doi.org/10.1109/TMECH.2017.2748606) (`lu-tongue`)
- **Notes:** Relevant to [P1](./projects/P1-oral-cavity.md) as a candidate way to actuate
  the tongue (pneumatic chambers) and to make it (3D-printed molds, room-temperature cast silicone).

## Miscellaneous references

### Soft robots

1. Soft Robot Toolkit: <https://softroboticstoolkit.com/>
2. Human Robot Facial Coexpression: <https://www.science.org/doi/epdf/10.1126/scirobotics.adi4724> (same work as [R3](#r3-human-robot-facial-coexpression))
3. \$6K to \$8K open source robot: <https://arxiv.org/pdf/2509.09364>
4. ROBEL open source actuators: <https://arxiv.org/pdf/1909.11639>

### Physiology overviews

1. [Mechanics of human voice production and control](https://pubs.aip.org/jasa/article/140/4/2614/920673/Mechanics-of-human-voice-production-and-control), The Journal of the Acoustical Society of America
2. [Suckling, Feeding, and Swallowing: Behaviors, Circuits, and Targets for Neurodevelopmental Pathology](https://www.annualreviews.org/doi/10.1146/annurev-neuro-100419-100636), Annual Review of Neuroscience
3. Sundar et al. (2021), *Evaluation of Human Ear Anatomy and Functionality by Axiomatic Design*, Biomimetics. DOI [10.3390/biomimetics6020031](https://doi.org/10.3390/biomimetics6020031) (`sundar-ear`)
4. Amorim et al. (2022), *Opto-Mechanical Eye Models, a Review on Human Vision Applications and Perspectives for Use in Industry*, Sensors. DOI [10.3390/s22197686](https://doi.org/10.3390/s22197686) (`amorim-eye`)
5. Sharma et al. (2019), *Sense of Smell: Structural, Functional, Mechanistic Advancements and Challenges in Human Olfactory Research*, Current Neuropharmacology. DOI [10.2174/1570159X17666181206095626](https://doi.org/10.2174/1570159X17666181206095626) (`sharma-smell`)
6. Gravina et al. (2013), *Human Biology of Taste*, Annals of Saudi Medicine. DOI [10.5144/0256-4947.2013.217](https://doi.org/10.5144/0256-4947.2013.217) (`gravina-taste`)
7. Ingawalé and Goswami (2012), *Biomechanics of the Temporomandibular Joint*, a chapter in *Human Musculoskeletal Biomechanics*. DOI [10.5772/33702](https://doi.org/10.5772/33702) (`ingawale-tmj`)
8. [Hill model of muscle contraction](https://en.wikipedia.org/wiki/Hill%27s_muscle_model)
9. Lee and Terzopoulos (2006), *Heads Up! Biomechanical Modeling and Neuromuscular Control of the Neck*, ACM Transactions on Graphics (SIGGRAPH 2006). DOI [10.1145/1141911.1142013](https://doi.org/10.1145/1141911.1142013) (`lee-neck`)
10. Newman et al. (2016), *A Model of Human Orientation and Self-Motion Perception during Body Acceleration: The Orientation Modeling System*, USAARL Report No. 2016-22, U.S. Army Aeromedical Research Laboratory. Approved for public release; no DOI. [DTIC AD1031414](https://apps.dtic.mil/sti/tr/pdf/AD1031414.pdf) (`newman-orientation`)
11. Barlow (2009), *Central pattern generation involved in oral and respiratory control for feeding in the term infant*, Current Opinion in Otolaryngology & Head and Neck Surgery. DOI [10.1097/MOO.0b013e32832b312a](https://doi.org/10.1097/MOO.0b013e32832b312a) (`barlow-cpg`)

### Overview papers

1. Hadders-Algra (2018), *Early human motor development: From variation to the ability to vary and adapt*, Neuroscience & Biobehavioral Reviews. DOI [10.1016/j.neubiorev.2018.05.009](https://doi.org/10.1016/j.neubiorev.2018.05.009) (`haddersalgra-early`)
2. Hyvärinen et al. (2014), *Current Understanding of What Infants See*, Current Ophthalmology Reports. DOI [10.1007/s40135-014-0056-2](https://doi.org/10.1007/s40135-014-0056-2) (`hyvarinen-infants`)
3. Tamilia et al. (2014), *Technological Solutions and Main Indices for the Assessment of Newborns' Nutritive Sucking: A Review*, Sensors. DOI [10.3390/s140100634](https://doi.org/10.3390/s140100634) (`tamilia-sucking`)

[Research plan](./README.md)
