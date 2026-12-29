<picture>
  <source media="(max-width: 600px)" srcset="assets/profile-banner-mobile.svg">
  <img src="assets/profile-banner.svg" width="100%" alt="Hossein Shahverdi. Building intelligent systems, and finding out when not to trust them. A terminal sketch shows five sampled curves that agree with each other but drift away from a dashed reference curve.">
</picture>

I'm a research-oriented engineer with an MSc in Electrical Engineering (Telecommunications Systems). I build machine learning and navigation systems, then look for the conditions under which they stop being reliable.

Two of the projects below ask the same question in different fields: when every source agrees, is the answer right, or are they all wrong together?

[LinkedIn](https://www.linkedin.com/in/hossein-shahverdi/) &nbsp;/&nbsp; [GitHub](https://github.com/HosseinShahverdi)

## Research and engineering focus

| Area | What I work on |
| :--- | :--- |
| **Trustworthy AI and uncertainty** | When a confidence signal deserves to be believed, and when a prediction should be rejected |
| **Medical imaging and computer vision** | Segmentation, report analysis and image-to-image translation |
| **Vision-language models** | Hallucinations that repeat across samples instead of averaging out |
| **Domain generalization and conformal prediction** | Whether a risk guarantee still holds on data from a new domain |
| **GNSS/IMU fusion and robust navigation** | Satellite errors that agree with each other and pass as good measurements |
| **Software engineering** | Full-stack web and mobile applications, and the code behind the experiments |

## Featured projects

<img src="assets/project-cxr.svg" width="100%" alt="Sketch: columns of five repeated model outputs above a reference. In two outlined columns all five outputs agree and the reference disagrees.">

### Consistent hallucinations in chest X-ray reports

Samples five MedGemma-4B reports for each of 900 CheXpert Plus cases, then examines, finding by finding, where repeated generations agree and are still incorrect.

`Python` `MedGemma-4B` `CheXpert Plus` `agreement analysis` `selective prediction` `hallucination detection`

Repository: [cxr-hallucination-uncertainty](https://github.com/HosseinShahverdi/cxr-hallucination-uncertainty)

<br>

<img src="assets/project-fundus.svg" width="100%" alt="Sketch: a predicted contour matches the reference on one training domain and drifts from it on four unseen domains.">

### Fundus segmentation under domain shift

Trains a U-Net for optic disc and cup segmentation on one of five public fundus domains, then tests whether its uncertainty estimates and conformal risk guarantee survive on the four it has not seen.

`PyTorch` `U-Net` `domain generalization` `uncertainty estimation` `conformal risk control`

Repository: [fundus-dg-conformal](https://github.com/HosseinShahverdi/fundus-dg-conformal)

<br>

<img src="assets/project-gnss.svg" width="100%" alt="Sketch: one faulty satellite is visible because it disagrees with the others. When all satellites share a fault, they agree on a position that is offset from the true one.">

### Consistent faults in GNSS/IMU fusion

Injects faults into a tightly coupled GNSS/IMU factor graph to study why robust losses that handle isolated outliers struggle with errors that are consistent across satellites.

`GTSAM` `factor graphs` `robust optimization` `GNSS` `IMU`

> **Preliminary results.** One driving sequence and three fault windows so far, with settings chosen on the same data.

Repository: [gnss-fusion](https://github.com/HosseinShahverdi/gnss-fusion)

<br>

<img src="assets/project-cyclegan.svg" width="100%" alt="Sketch: a stack of 2D slices is translated from modality A to modality B by generator G, and back to A by generator F.">

### Dual-CycleGAN for medical image translation

Translates medical images between modalities using two generators and two discriminators. The repository is related to a [published study on multi-contrast MRI synthesis](https://doi.org/10.1186/s43055-024-01287-y) that I co-authored.

`TensorFlow 1.x` `GANs` `medical imaging`

> **Scope of the code.** This release processes 2D slices with 2D convolutions. It is not a verified implementation of the 3D architecture described in the paper.

Repository: [3D-Dual-CycleGAN](https://github.com/HosseinShahverdi/3D-Dual-CycleGAN)

## Technology

Tools I have used in research and software projects, not a ranking of proficiency.

**Programming languages**

![Python](https://img.shields.io/badge/Python-111B15?style=flat-square&logo=python&logoColor=39FF88)
![TypeScript](https://img.shields.io/badge/TypeScript-111B15?style=flat-square&logo=typescript&logoColor=39FF88)
![JavaScript](https://img.shields.io/badge/JavaScript-111B15?style=flat-square&logo=javascript&logoColor=39FF88)
![PHP](https://img.shields.io/badge/PHP-111B15?style=flat-square&logo=php&logoColor=39FF88)

**Machine learning and deep learning**

![PyTorch](https://img.shields.io/badge/PyTorch-111B15?style=flat-square&logo=pytorch&logoColor=39FF88)
![TensorFlow](https://img.shields.io/badge/TensorFlow-111B15?style=flat-square&logo=tensorflow&logoColor=39FF88)
![scikit-learn](https://img.shields.io/badge/scikit--learn-111B15?style=flat-square&logo=scikitlearn&logoColor=39FF88)
![Transformers](https://img.shields.io/badge/Transformers-111B15?style=flat-square&logo=huggingface&logoColor=39FF88)
![NumPy](https://img.shields.io/badge/NumPy-111B15?style=flat-square&logo=numpy&logoColor=39FF88)

**Computer vision and medical imaging**

![OpenCV](https://img.shields.io/badge/OpenCV-111B15?style=flat-square&logo=opencv&logoColor=39FF88)
![SimpleITK](https://img.shields.io/badge/SimpleITK-111B15?style=flat-square&labelColor=111B15)
![NiBabel](https://img.shields.io/badge/NiBabel-111B15?style=flat-square&labelColor=111B15)

**Frontend and backend development**

![React](https://img.shields.io/badge/React-111B15?style=flat-square&logo=react&logoColor=39FF88)
![Next.js](https://img.shields.io/badge/Next.js-111B15?style=flat-square&logo=nextdotjs&logoColor=39FF88)
![Flutter](https://img.shields.io/badge/Flutter-111B15?style=flat-square&logo=flutter&logoColor=39FF88)
![Node.js](https://img.shields.io/badge/Node.js-111B15?style=flat-square&logo=nodedotjs&logoColor=39FF88)
![Laravel](https://img.shields.io/badge/Laravel-111B15?style=flat-square&logo=laravel&logoColor=39FF88)

**Databases and tools**

![MySQL](https://img.shields.io/badge/MySQL-111B15?style=flat-square&logo=mysql&logoColor=39FF88)
![MongoDB](https://img.shields.io/badge/MongoDB-111B15?style=flat-square&logo=mongodb&logoColor=39FF88)
![Git](https://img.shields.io/badge/Git-111B15?style=flat-square&logo=git&logoColor=39FF88)
![GTSAM](https://img.shields.io/badge/GTSAM-111B15?style=flat-square&labelColor=111B15)
![LaTeX](https://img.shields.io/badge/LaTeX-111B15?style=flat-square&logo=latex&logoColor=39FF88)

## GitHub activity

<a href="https://github.com/HosseinShahverdi?tab=repositories"><img src="assets/github-activity.svg" width="100%" alt="GitHub activity: contributions over the last 12 months, longest streak and most-used languages in public repositories."></a>

## Contact

I'm glad to hear from people working on reliable machine learning, medical imaging or navigation.

<a href="https://www.linkedin.com/in/hossein-shahverdi/"><img src="assets/link-linkedin.svg" height="36" alt="LinkedIn: hossein-shahverdi"></a>
<a href="https://github.com/HosseinShahverdi"><img src="assets/link-github.svg" height="36" alt="GitHub: HosseinShahverdi"></a>
