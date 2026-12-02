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
- **Notes:** This is the basis of [P1: Oral cavity](./projects/P1-oral-cavity.md).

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

### Overview papers

1. Hadders-Algra (2018), *Early human motor development: From variation to the ability to vary and adapt*, Neuroscience & Biobehavioral Reviews. DOI [10.1016/j.neubiorev.2018.05.009](https://doi.org/10.1016/j.neubiorev.2018.05.009) (`haddersalgra-early`)
2. Hyvärinen et al. (2014), *Current Understanding of What Infants See*, Current Ophthalmology Reports. DOI [10.1007/s40135-014-0056-2](https://doi.org/10.1007/s40135-014-0056-2) (`hyvarinen-infants`)
