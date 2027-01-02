# ICIK AI Model Adapters

![Concept illustration — not a real product or certification](assets/adapters-hero.png)

**Hosted and local AI model interoperability / Interopérabilité des modèles IA distants et locaux**

[English](#english) · [Français](#français)

## English

An Icikonshop Robotics initiative supporting future interoperability.

### Planned scope

GPT initially; Claude, Gemini, Mistral and local models are candidates. Common text, multimodal and tool interfaces, synthetic mocks, contract tests and privacy safeguards. Private orchestration, memory, personality, routing and model weights remain separate. Physical safety must remain independent.

### Participation and status

Propose requirements through [GitHub Issues](https://github.com/Icikonshop/icik-ai-model-adapters/issues). Use synthetic data; do not disclose credentials, personal information or proprietary third-party code. Physical integration requires explicit authorization and independent safety controls.

Early-stage public presentation. No operational adapter or provider partnership is announced. Licensing remains under review; no open-source license is granted.

## Français

Une initiative d'Icikonshop Robotics pour la future interopérabilité.

### Périmètre envisagé

GPT initialement ; Claude, Gemini, Mistral et modèles locaux sont des pistes. Interfaces communes de texte, multimodalité et outils, simulations fictives, tests de contrats et protection de la confidentialité. L'orchestration privée, la mémoire, la personnalité, le routage et les poids des modèles restent distincts. La sécurité physique doit rester indépendante.

### Participation et statut

Proposez vos besoins via les [Issues GitHub](https://github.com/Icikonshop/icik-ai-model-adapters/issues). Utilisez des données fictives ; ne divulguez ni identifiants, ni données personnelles, ni code propriétaire tiers. L'intégration physique exige une autorisation explicite et des contrôles de sécurité indépendants.

Présentation publique en phase initiale. Aucun adaptateur opérationnel ni partenariat fournisseur n'est annoncé. Les licences restent en étude ; aucune licence open source n'est accordée.

## Prototype / Brouillon v0.1.0

Draft v0.1.0 implements two deterministic fictional adapters with a common request/response contract and predefined scenarios. The wrappers reject arbitrary input and inconsistent responses. No actual AI model, provider integration, generated intelligence, personal data, cloud service or keys are used.

Le brouillon v0.1.0 fournit deux adaptateurs fictifs déterministes avec interface commune et scénarios prédéfinis. L'interface refuse les entrées arbitraires et réponses incohérentes. Aucun modèle réel, fournisseur, intelligence générative, donnée personnelle, service cloud ou identifiant utilisé.

Use an isolated Python environment / Utiliser un environnement Python isolé :

```sh
python demo.py
python -m unittest discover -s tests -v
```

[Local licensing / Licences](LICENSING.md) · [Roadmap](ROADMAP.md) · [Changelog](CHANGELOG.md)

## Related projects / Projets associés

- [icik-robot-brain-sdk](https://github.com/Icikonshop/icik-robot-brain-sdk)
- [icik-robot-brain-api](https://github.com/Icikonshop/icik-robot-brain-api)
- [ICIK Robotics Community](https://github.com/Icikonshop/icik-robotics-community)

## Community documents / Documents communautaires

- [CONTRIBUTING](https://github.com/Icikonshop/icik-robotics-community/blob/main/CONTRIBUTING.md)
- [CODE_OF_CONDUCT](https://github.com/Icikonshop/icik-robotics-community/blob/main/CODE_OF_CONDUCT.md)
- [SECURITY](https://github.com/Icikonshop/icik-robotics-community/blob/main/SECURITY.md)
- [GOVERNANCE](https://github.com/Icikonshop/icik-robotics-community/blob/main/GOVERNANCE.md)
- [LICENSING](https://github.com/Icikonshop/icik-robotics-community/blob/main/LICENSING.md)
- [ROADMAP](https://github.com/Icikonshop/icik-robotics-community/blob/main/ROADMAP.md)
- [SAFETY](https://github.com/Icikonshop/icik-robotics-community/blob/main/SAFETY.md)
- [PARTNERSHIPS](https://github.com/Icikonshop/icik-robotics-community/blob/main/PARTNERSHIPS.md)

© 2026–2027 Icikonshop SASU. See / Voir [LICENSING.md](LICENSING.md).
