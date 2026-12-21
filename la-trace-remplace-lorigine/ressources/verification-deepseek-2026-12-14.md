# Vérification des affirmations de DeepSeek — 14/12/2026

Source : discussion Christian / DeepSeek (copie brute : `sources-brutes/deepseek-2026-12-14.md`). Protocole de maïeutique artificielle, porte 2. Article de référence non modifié.

**Limite de lecture.** La copie du fichier lisible par le sous-agent est tronquée : les lignes 1 à 28 (début de la première réponse sur la Chine) et les 8 dernières lignes (après l'item de Toulouse) sont remplacées par « lines not shown ». Les éléments qui y figurent (seuils news.cn, Tsinghua/Sichuan, Shi Kan, Qingchun Shikan, Fanqie, Yale/Cornell…) ont donc été vérifiés d'après la liste de la consigne et par recherches indépendantes ; les formulations exactes de DeepSeek pour ces éléments sont reconstituées.

## Comptes par statut (47 fiches)

- vérifié : 28
- partiellement vérifié : 16
- non vérifié : 2
- contredit ou introuvable : 1

**Éléments inventés ou déformés** (marqués ⚠ ci-dessous) :
- Revue Shi Kan (《诗刊》) refusant l'IA — partiellement vérifié
- Chen Qiufan : « le seul manquement moral est de dissimuler » — partiellement vérifié
- Écrivain « Stankova » accusé à tort d'utiliser l'IA — contredit ou introuvable
- CNKI : service « AIGC检测 » — partiellement vérifié
- « Dominance substantielle » (实质性主导), échafaudage vs substitut, traçabilité du dialogue insuffisante — partiellement vérifié
- Lignes directrices du ministère pour les thèses (ahnu.edu.cn), citées pour les « faux positifs » — partiellement vérifié
- Étude de l'« ISP RAS » sur les retouches humaines — partiellement vérifié
- ru-humanizer — partiellement vérifié
- Lettre de députés au ministre sur Antiplagiat — partiellement vérifié
- Sénatrice « Altavaeva » — partiellement vérifié
- Politiques d'universités russes (pravojournal.ru) et vibe coding — partiellement vérifié
- Chercheuse de Toulouse et « Regenerate response » (C&EN) — vérifié
- KDE : règles sur les LLM — partiellement vérifié
- Note ACM sur le vibe coding — partiellement vérifié

---

## Chine

### 1. Seuils de 15 à 40 % de contenu « AIGC » dans les universités chinoises (news.cn)
- **Statut : partiellement vérifié**
- **DeepSeek dit** : Tests de détection imposés aux mémoires depuis 2025, seuils de 15 à 40 % selon les établissements.
- **Source réelle** : Xinhua/CCTV, « 大学生作业“AI味儿”变浓了？怎么管？ », 27/02/2025 (xinhuanet.com) ; avis de l'Université du Sichuan, 09/04/2025 ; Xinhua, « As Chinese universities use AI detectors to screen theses… », 23/11/2026.
- **Ce qu'elle soutient** : Fourchette confirmée : Université des sciences et technologies de Tianjin ≤ 40 % (reconduit en 2025) ; Sichuan ≤ 20 % (lettres) et ≤ 15 % (sciences, ingénierie, médecine) ; ECNU 20 % « de contenu directement généré » sans modification. Xinhua 2026 : « de nombreuses universités » ont adopté des seuils.
- **Écarts, limites** : Ce n'est pas une règle nationale : chaque établissement fixe son seuil. L'URL news.cn exacte citée par DeepSeek n'est pas dans la partie du fichier que j'ai pu lire. Xinhua 2026 ajoute que ces seuils « manquent de fondement scientifique solide » et alimentent un marché gris de services de baisse du score.
- **Source ajoutée** : Xinhua, 23/11/2026 (version anglaise : english.scio.gov.cn/m/chinavoices/2026-11/23/content_118785485.html).

### 2. Université Tsinghua : interdiction de soumettre du texte ou du code généré par IA
- **Statut : vérifié**
- **DeepSeek dit** : Tsinghua interdit de soumettre du texte ou du code généré par IA comme production personnelle sans déclaration, et d'utiliser l'IA pour « remplacer l'entraînement académique ».
- **Source réelle** : « 清华大学人工智能教育应用指导原则 » (novembre 2025), relayé par Tsinghua (tsinghua.edu.cn/info/1176/122770.htm, 26/11/2025) et China Youth Daily (27/11/2025). Les deux liens cités par DeepSeek sont morts (sdetv : 504 ; 163.com : 404).
- **Ce qu'elle soutient** : Texte original : « 严禁将人工智能生成的文本、代码等内容直接复制或简单转述后作为学业成果提交 » (« il est strictement interdit de soumettre comme résultat académique des textes ou du code générés par l'IA, copiés directement ou simplement reformulés »). Pour les étudiants de master/doctorat : « 禁止用人工智能代替本应由本人进行的学术训练 » (interdit de remplacer l'entraînement académique que l'étudiant doit faire lui-même). L'obligation de déclaration (« 披露声明 ») est un principe distinct.
- **Écarts, limites** : « Sans déclaration » est une glose de DeepSeek : l'interdiction porte sur la soumission directe ou la simple reformulation, même si l'on déclare. L'opposition ingénieurs / humanités est traitée dans une fiche séparée (non vérifiée).

### 3. Université du Sichuan : règles IA et seuils
- **Statut : vérifié**
- **DeepSeek dit** : Règles de l'Université du Sichuan sur l'IA.
- **Source réelle** : Avis du bureau des affaires pédagogiques, « 关于开展2025届本科毕业论文（设计）学术不端行为检测工作的通知 », 09/04/2025 (jwc.scu.edu.cn/info/1047/9802.htm), en application de la « 四川大学本科教育教学人工智能工具应用规范（试行） » (川大教〔2025〕28号).
- **Ce qu'elle soutient** : « 文科类毕业论文（设计）AI生成内容占比不超过20%，理工医科类毕业论文（设计）AI生成内容占比不超过15% » (lettres ≤ 20 %, sciences-ingénierie-médecine ≤ 15 %) ; détection à 100 % des mémoires, outil laissé au choix des facultés.
- **Écarts, limites** : Seuil « en principe », à titre de référence pour les facultés. Le texte du règlement n° 28 n'a pas été ouvert (seulement l'avis qui le cite).

### 4. Revue Shi Kan (《诗刊》) refusant l'IA ⚠
- **Statut : partiellement vérifié**
- **DeepSeek dit** : Shi Kan refuse tout texte coécrit avec l'IA.
- **Source réelle** : Couverture News / Tencent News, 23/02/2025 ; Jiefang Daily via chinawriter.com.cn, 07/03/2025.
- **Ce qu'elle soutient** : Le 06/02/2025, le rédacteur en chef adjoint Huo Junming publie dans sa messagerie : « 目前已发现个别人用AI生成的诗投稿，我们已经有检测AI写作的软件。如有此类情况，作者将拉入黑名单，在《诗刊》永不刊用。 » (« Nous avons constaté que quelques personnes soumettent des poèmes générés par IA ; nous disposons d'un logiciel de détection. Dans ce cas, l'auteur sera mis sur liste noire et jamais publié dans Shi Kan. »).
- **Écarts, limites** : La déclaration vise les poèmes « générés par IA » soumis ; elle ne dit rien de la coécriture déclarée. Le même reportage note que d'autres revues (« Octobre », « Qingchun ») invitent au contraire à écrire avec l'IA.

### 5. Revue Qingchun Shikan (《青春诗刊》)
- **Statut : vérifié**
- **DeepSeek dit** : Qingchun Shikan refuse l'IA.
- **Source réelle** : Jiefang Daily (施晨露), 07/03/2025, via chinawriter.com.cn/n1/2025/0307/c403994-40433107.html.
- **Ce qu'elle soutient** : « 那些用AI写作投稿的人，你要点脸吧！ » (« Vous qui soumettez des textes écrits avec l'IA, ayez un peu de décence ! ») ; liste noire et « jamais publié » en cas de récidive.
- **Écarts, limites** : Ne pas confondre avec la revue littéraire nankinoise 《青春》, qui a lancé un appel « 代码与诗行相遇 » pour embrasser l'IA. Les deux revues attaquent la soumission d'un texte IA présenté comme original, pas une coécriture ouvertement déclarée.

### 6. Plateforme Fanqie Xiaoshuo (番茄小说)
- **Statut : partiellement vérifié**
- **DeepSeek dit** : Fanqie encourage l'IA tout en interdisant le recyclage de textes et la production de masse.
- **Source réelle** : Jiemian / 海克财经 (何旭), « 番茄小说的AI难题 » ; page contractuelle officielle de Fanqie non récupérée (délai dépassé).
- **Ce qu'elle soutient** : L'écran de dépôt demande « 如果你上传的作品采用人工智能相关的工具进行合成/生成，需如实勾选 » (« si l'œuvre est synthétisée/générée avec des outils d'IA, cochez honnêtement ») ; sans déclaration sincère, l'œuvre peut ne pas passer la modération. Annonce du 7 avril : gouvernance des contenus « de faible qualité » massivement générés ; l'IA d'assistance est reconnue comme utile. Cette obligation d'étiquetage découle des « 人工智能生成合成内容标识办法 » (14/03/2025, en vigueur le 01/09/2025).
- **Écarts, limites** : « Recyclage de textes » n'apparaît pas dans ce que j'ai lu. Le mot « encourage » est excessif : la plateforme tolère et encadre.
- **Source ajoutée** : Texte officiel des Mesures d'étiquetage à ouvrir avant toute citation.

### 7. Xu Ben (徐贲) et le « AI腔 / AI味 »
- **Statut : vérifié**
- **DeepSeek dit** : Xu Ben critique l'obsession du « style IA » et les comportements hypocrites (écrire avec l'IA puis effacer les traces).
- **Source réelle** : China Newsweek (中国新闻周刊), entretien « “不要集体沉默，不要加入互相欺骗和伪装的游戏” », 06/11/2026, 13:35, repris par 163.com (LB2A1C8A0514BE2Q).
- **Ce qu'elle soutient** : Confirmé. Xu Ben (professeur émérite, Saint Mary's College of California) : « 以前是用AI写一篇文章，现在是，用AI写一篇文章，再让AI查AI痕迹，又让AI去除AI痕迹，同一件事做了三遍，投稿给刊物，还要编一个怎么用AI的故事。(…) 劳动成本增加了好几倍，思想却没因此多走一步，反倒把作者、编辑、审稿人都训练成了演员。 » = « Avant, on écrivait un article avec l'IA ; maintenant on l'écrit avec l'IA, on demande à l'IA de chercher les traces d'IA, puis de les effacer : trois fois la même chose (…) le travail a été multiplié, la pensée n'a pas avancé d'un pas, et l'on a formé auteurs, éditeurs et relecteurs à jouer la comédie. » Et : « 重要的并非是否用了AI这个工具，而是问题是你自己的吗，判断是你自己的吗，你为自己的问答和文字负责吗。 » (« Ce qui compte n'est pas d'avoir utilisé l'IA, mais de savoir si les questions sont les vôtres, si le jugement est le vôtre, si vous répondez de vos textes. »)
- **Écarts, limites** : Il récuse le terme même : le « goût IA » serait « une illusion, un faux problème » (« 本来就是一个幻觉，一个伪问题 »). Il est partie prenante : ses deux livres de 2026 sont accusés de « AI味 » et il défend la « 共笔 » (coécriture). Ne pas le présenter comme arbitre neutre.

### 8. Chen Qiufan : « le seul manquement moral est de dissimuler » ⚠
- **Statut : partiellement vérifié**
- **DeepSeek dit** : Chen Qiufan affirme que « le seul manquement moral est de dissimuler ».
- **Source réelle** : China Newsweek (李静), « 陈楸帆：科幻作家走进科幻 », 12/08/2026, repris par chinawriter.com.cn/n1/2026/0812/c404081-40778281.html.
- **Ce qu'elle soutient** : Phrase réelle, mais tirée de l'article 4 de la Charte, que l'article rapporte : « 我承诺，如实说清AI在哪些环节帮了我，不冒充纯粹原创，不隐瞒真实的协作——在如何与AI协作这件事上，唯一的失德是隐瞒。 » Ce que dit Chen lui-même : « 争议的核心其实并非AI，而在于透明度——作家与读者之间存在的那份隐性契约 » (« le cœur de la polémique n'est pas l'IA mais la transparence, ce contrat implicite entre l'écrivain et le lecteur »).
- **Écarts, limites** : Citation attribuée au mauvais auteur : c'est un engagement de la Charte, lancée par son ami Yang Zhiping (阳志平). À citer ainsi : « la Charte dispose que… ».

### 9. « Charte des créateurs à l'ère de l'IA »
- **Statut : vérifié**
- **DeepSeek dit** : Charte qui classe les niveaux de participation de l'IA.
- **Source réelle** : Même article (chinawriter, 12/08/2026).
- **Ce qu'elle soutient** : Titre exact : « 《AI时代创作者公约》 », lancée par Yang Zhiping ; « 按照AI参与程度，设计了不同标注方式 » (étiquettes selon le degré de participation de l'IA, à joindre à chaque œuvre).
- **Écarts, limites** : Le texte intégral de la Charte (niveaux, signataires) n'a pas été consulté.

### 10. Écrivain « Stankova » accusé à tort d'utiliser l'IA ⚠
- **Statut : contredit ou introuvable**
- **DeepSeek dit** : Le cas de l'écrivain Stankova, accusé à tort, fut résolu par l'examen des brouillons et des notes.
- **Source réelle** : Le lien cité (澎湃新闻, 李斯扬 et 季寺, 27/08/2026, chinawriter.com.cn/n1/2026/0827/c404033-40787096.html) ne contient aucun « Stankova ».
- **Ce qu'elle soutient** : Le fait existe sous un autre nom : l'écrivain trinidadien Jamir Nazir (« 贾米尔·纳齐尔 »), nouvelle « The Serpent in the Grove » (« 蛇林 »), lauréat régional du Commonwealth Short Story Prize ; Pangram l'a jugée « 100 % générée ». Déclaration de Razmi Farook, directrice générale de la Commonwealth Foundation, 22/06/2026 : « We also examined evidence related to the development of their stories, including working drafts, time-stamped documents and notes. (…) we are satisfied that AI was not used to write the winning stories. » La Fondation précise n'avoir pas employé d'outils d'IA. La nouvelle a ensuite remporté le prix général (The Guardian, 01/07/2026).
- **Écarts, limites** : « Stankova » : nom introuvable, probable invention ou déformation. (Détail de la dictée vocale rapporté par un résumé de recherche seulement : à vérifier dans The Guardian avant usage.)
- **Source ajoutée** : Commonwealth Foundation, « 2026 Commonwealth Short Story Prize Update », 22/06/2026 ; The Guardian, 01/07/2026.

### 11. Article source : de la détection du texte au suivi du processus
- **Statut : vérifié**
- **DeepSeek dit** : (Lien cité à plusieurs reprises par DeepSeek pour la bascule vers le processus.)
- **Source réelle** : 澎湃新闻 (李斯扬, 季寺), « “人机协作写作”时代的作者之问和Z世代的困境 », 27/08/2026, section « “抓AI”：从文本鉴别到过程追踪 ».
- **Ce qu'elle soutient** : Lu : « 与其继续从文本表面判断它像不像AI写的，不如追溯这篇作品实际上是怎样写出来的。 » (« plutôt que de juger sur la surface du texte s'il ressemble à de l'IA, mieux vaut remonter à la manière dont l'œuvre a réellement été écrite »). Mentionne aussi la réprimande du Financial Times (18/08/2026) pour un article dont le brouillon avait été compressé par IA, et un professeur de Berkeley (19/08/2026).
- **Écarts, limites** : Article d'analyse, pas un texte réglementaire. Le Financial Times et Berkeley sont cités de seconde main : non ouverts.

### 12. CNKI : service « AIGC检测 » ⚠
- **Statut : partiellement vérifié**
- **DeepSeek dit** : Détecteur CNKI, centré sur les « textes mixtes homme-machine ».
- **Source réelle** : Page officielle chn.oversea.cnki.net/index/originality/AIGC.html.
- **Ce qu'elle soutient** : Le service existe et compare « 语言模式和语义逻辑 ».
- **Écarts, limites** : La page officielle parle de « 中英文混合文本 » (textes mixtes chinois-anglais), pas de textes mixtes homme-machine. Une page tierce (checksvip.com, fiabilité faible) évoque une version 4.0 de janvier 2026 : non retenue.

### 13. Zhuque (朱雀) de Tencent : déploiement à Pékin et à CUHK, précision > 90 %
- **Statut : non vérifié**
- **DeepSeek dit** : Déployé sur les réseaux internes de l'Université de Pékin et de l'Université chinoise de Hong Kong ; précision revendiquée > 90 %.
- **Source réelle** : ccf.org.cn/EDC2025/news_d_2053 : page dynamique sans contenu exploitable.
- **Ce qu'elle soutient** : L'outil existe (matrix.tencent.com/ai-detect, page JavaScript non lisible) ; des sources secondaires non vérifiées parlent de 92 % de précision pour le texte.
- **Écarts, limites** : Aucune source primaire lue pour les déploiements à Pékin et Hong Kong ni pour le seuil de 90 %.

### 14. Wanfang « 万方文察 »
- **Statut : vérifié**
- **DeepSeek dit** : Service intégrant similarité, détection d'images et AIGC.
- **Source réelle** : wencha.wanfangdata.com.cn (page officielle) ; le lien cité (t4.sciengine.com) renvoie une page vide.
- **Ce qu'elle soutient** : « 文本AIGC检测 : 可识别主流AI工具生成文本内容，提供全文标注报告 » ; services de similarité, d'images, de références, de format.
- **Écarts, limites** : Aucun chiffre de performance publié sur la page.

### 15. Meiya « 慧眼 » 鉴真
- **Statut : vérifié**
- **DeepSeek dit** : Détection multimodale, précision moyenne > 95 %, près de 500 méthodes de falsification.
- **Source réelle** : Page du fabricant (SDIC Meiya, 20/10/2026) : myai.sdic.com.cn/…/1793683469098164.htm.
- **Ce qu'elle soutient** : « 主流AI生成合成内容检测平均准确率超 95%，F1 超 90% » ; « 可识别近 500 种伪造手段 ».
- **Écarts, limites** : Chiffres du vendeur, sans protocole ; le texte n'est qu'une des quatre modalités (détecter si généré, réécrit ou poli). Ne pas les citer comme performance établie.

### 16. Détecteurs peu fiables, contournés par les « humaniseurs » (ACM DL 10.1145/3806096.3844871)
- **Statut : partiellement vérifié**
- **DeepSeek dit** : Des études montrent des faux positifs élevés et un contournement quasi total par les humaniseurs.
- **Source réelle** : Le DOI ACM n'a pas pu être ouvert (délai dépassé, deux essais).
- **Ce qu'elle soutient** : La substance est confirmée par Xinhua (23/11/2026) : des plateformes ont classé « Clair de lune sur l'étang aux lotus » de Zhu Ziqing et des textes de Lu Xun à plus de 80 % générés par IA ; Zhang Linghan (Université de sciences politiques et de droit de Chine) : un pourcentage ne peut « serve as reliable evidence of academic misconduct ».
- **Écarts, limites** : Étude ACM non vérifiée ; « contournement quasi total » non retrouvé en ces termes dans Xinhua.
- **Source ajoutée** : Xinhua, 23/11/2026.

### 17. « Dominance substantielle » (实质性主导), échafaudage vs substitut, traçabilité du dialogue insuffisante ⚠
- **Statut : partiellement vérifié**
- **DeepSeek dit** : Les institutions chinoises jugent la traçabilité du dialogue nécessaire mais insuffisante ; critère : « dominance substantielle » de l'étudiant, « autorité cognitive » (认知主导权), « rédacteur substitut » (代笔者).
- **Source réelle** : Xinhua/SCIO 23/11/2026 (lu) ; jw.cqust.edu.cn (PDF illisible : 336 caractères) ; Zhihu (accès refusé).
- **Ce qu'elle soutient** : Xinhua cite Zhang Linghan : la question clé est de savoir si l'apport de l'étudiant reste « substantive and dominant » ; recherche, polissage, plan : acceptables ; si l'IA fournit les idées centrales ou le corps du texte, il faut le déclarer. Elle recommande une divulgation transparente, une évaluation par le processus et un suivi par le directeur de thèse.
- **Écarts, limites** : C'est l'opinion d'une juriste interrogée, pas une règle institutionnelle. Les termes 认知主导权 et 代笔者 n'ont pas été retrouvés dans une source lisible.

### 18. Lignes directrices du ministère pour les thèses (ahnu.edu.cn), citées pour les « faux positifs » ⚠
- **Statut : partiellement vérifié**
- **DeepSeek dit** : Source citée pour : détecteurs peu fiables, contrôle déplacé vers la soutenance orale.
- **Source réelle** : « 规范研究生学位论文与实践成果中人工智能工具使用指南 », élaboré à la demande de la Direction de la gestion des grades et de la formation doctorale du ministère de l'Éducation par l'Association chinoise des grades et de l'enseignement supérieur, 14/05/2026 (gs.ahnu.edu.cn/info/1024/20519.htm).
- **Ce qu'elle soutient** : Meilleure pièce chinoise pour la thèse de Christian. Art. 7 : déclaration obligatoire (nom de l'outil, version, URL, usage, étape, paramètres, validation). Art. 8 : « 学位论文答辩…原则上应设置人工智能工具使用质询程序，学位申请人应主动履行报告义务，并提供可追溯或可验证依据。在各环节的答辩过程中，学位申请人须独立完成陈述和问答 » (soutenance avec « procédure d'interrogation sur l'usage des outils d'IA », éléments « traçables ou vérifiables », le candidat répond seul). Art. 6 : « 核心论点和创新贡献须由学位申请人提出并完成 » (arguments centraux et apport original à produire par le candidat).
- **Écarts, limites** : Aucune affirmation sur les faux positifs des détecteurs : citation hors sujet. L'autre lien (publish.cnki.net) n'a pas pu être ouvert.
- **Source ajoutée** : Source ajoutée à privilégier (texte officiel).

### 19. Valeur-travail marxiste et IA (Brill, cass.cn ×3, ruc.edu.cn, KPRF ×2)
- **Statut : partiellement vérifié**
- **DeepSeek dit** : La valeur marxiste est le travail abstrait, non la peine ; l'IA transfère de la valeur ancienne ; des marxistes russes (KPRF) critiquent le travail aliéné.
- **Source réelle** : Brill, essai sur Le Capital (chap. 8) ; marxism.cass.cn : Yu Tianyu (24/03/2025), Huang Zaisheng (09/04/2025), Xia Ying (12/11/2026) ; jxyyj.ruc.edu.cn (accès refusé) ; kprf.ru (Pravda, 03/10/2025 ; Vestnik n° 382, janvier 2026).
- **Ce qu'elle soutient** : Le point théorique est correct et conforme à Yu Tianyu : le capital constant ne fait que transférer de la valeur, seul le travail vivant crée de la valeur nouvelle (le texte discute justement si l'IA remet cela en cause).
- **Écarts, limites** : Je n'ai pas trouvé dans les deux documents du KPRF d'argument sur le « travail aliéné » appliqué à l'écriture : ils parlent d'IA qui « évince l'homme » et doit « servir la société ». Hors du cœur de l'article ; à ne pas citer sans lecture complète.

### 20. Tsinghua : code et écriture, ingénieurs vs humanités (« écrire, c'est penser »)
- **Statut : non vérifié**
- **DeepSeek dit** : Les enseignants d'ingénierie voient l'écriture comme un outil d'expression ; ceux de sciences humaines, comme « écrire, c'est penser ».
- **Source réelle** : sdetv.com.cn/edu/pc/informatization/GGNTNNSTUD.html (504) ; m.163.com/dy/article/KHF22FRU051496VC.html (404).
- **Ce qu'elle soutient** : Rien ne peut être confirmé.
- **Écarts, limites** : Liens morts, aucune source de remplacement trouvée pour cette opposition.

---

## Russie

### 21. Antiplagiat : faux positifs à 0,15 %
- **Statut : vérifié**
- **DeepSeek dit** : Détecteur 2026 à 0,15 % de faux positifs (par document).
- **Source réelle** : Antiplagiat, « «Антиплагиат» стал умнее », 09/07/2026 (antiplagiat.ru/news/antiplagiat-stal-umnee/).
- **Ce qu'elle soutient** : « Если ранее их доля составляла всего 1,55% по документам, то после обновления показатель снизился еще до 0,15%. В расчете по символам показатель оптимизирован с 0,08% до 0,005%. » (« La part de faux positifs, 1,55 % des documents, est tombée à 0,15 % ; par caractères, de 0,08 % à 0,005 %. ») Test sur 1 500 documents, une dizaine de modèles.
- **Écarts, limites** : Chiffre de l'éditeur, sur un petit échantillon ; l'éditeur écrit lui-même qu'aucun détecteur au monde ne peut garantir 100 % de précision. Chiffre à mettre en regard des plaintes de la fiche sur la lettre de députés.

### 22. Antiplagiat : 36 % de 2,73 millions de travaux au T2 2026 contre 22 %
- **Statut : vérifié**
- **DeepSeek dit** : 36 % des 2,73 millions de travaux contrôlés présentent des traces d'IA, contre 22 % un an plus tôt.
- **Source réelle** : Antiplagiat, « «Антиплагиат»: признаки ИИ обнаружены в каждой третьей студенческой работе », 17/07/2026.
- **Ce qu'elle soutient** : « Доля студенческих работ, содержащих признаки использования ИИ, выросла с 22% до 36% » ; 2,73 M de travaux ; 983,7 k contre 575,9 k. Part du contenu probablement généré à l'intérieur des documents : de 5,4 % à 8 %.
- **Écarts, limites** : « Traces » ≠ texte généré. L'éditeur prévient que la dynamique est faussée car l'algorithme a été amélioré pendant l'année. Il écrit aussi : « видеть не просто сам факт наличия ИИ в тексте, потому что это тупиковый путь, а характер, глубину и цели его использования » (« voir non le simple fait de la présence d'IA, car c'est une impasse, mais la nature, la profondeur et les buts de son usage »).

### 23. Antiplagiat 2.0 dans 20 universités
- **Statut : vérifié**
- **DeepSeek dit** : Système testé dans 20 universités, qui suit le processus de rédaction et laisse l'étudiant déclarer l'aide de l'IA.
- **Source réelle** : Antiplagiat, « Компания Антиплагиат запустила пилот системы «Антиплагиат 2.0» », 26/03/2026.
- **Ce qu'elle soutient** : « Система переходит от проверки итогового текста к мониторингу процесса создания работы » ; fonctions : contrôle de la rédaction en temps réel (fragments collés, temps de travail total, étapes), vérification d'originalité, catégorisation des fragments par l'auteur (brouillon personnel, citation, généré par IA). Quatre principes : usage réglementé, droits et données protégés, responsabilité du contenu, déclaration.
- **Écarts, limites** : Phase pilote (printemps 2026), produit encore au « titre de travail » le 09/07/2026. « Temps de frappe » : la source parle de temps de travail et de collages.

### 24. Étude de l'« ISP RAS » sur les retouches humaines ⚠
- **Statut : partiellement vérifié**
- **DeepSeek dit** : Étude de l'Institut des systèmes logiciels de l'Académie des sciences de Russie sur la détection des mots retouchés à la main.
- **Source réelle** : Malykh V.A., Dorosh M. (ITMO, Saint-Pétersbourg), « Detection of Human Edits in Russian Scientific Machine-Generated Texts », Trudy ISP RAN vol. 38, n° 3, partie 2, 2026, p. 149-160, DOI 10.15514/ISPRAS-2026-38(3)-26.
- **Ce qu'elle soutient** : Modèle de détection des retouches humaines sur des résumés d'articles scientifiques russes générés par divers LLM (données du concours AINL).
- **Écarts, limites** : L'étude est publiée dans les actes de l'ISP RAS, mais les auteurs sont de l'ITMO. Les textes sont des résumés (аннотации), pas des textes scientifiques complets.

### 25. Étude arXiv : le formatage (gras, italique) fait basculer le verdict
- **Statut : vérifié**
- **DeepSeek dit** : Supprimer gras et italique sans changer un caractère suffit à passer de « IA » à « humain ».
- **Source réelle** : S. Kirichenko (chercheur indépendant), « Same Origin, Different Verdicts: Text Production Conditions Confound Machine-Generated Text Detection in Russian », arXiv:2611.05385v1, 03/08/2026.
- **Ce qu'elle soutient** : Corpus de 1 882 documents en russe. Exemple détaillé : la suppression des marqueurs d'emphase laisse le profil complet identique (14 485 caractères, concordance octet pour octet) mais fait passer la probabilité d'origine machine de 0,97-1,00 à 0,03-0,23 pour les six modèles applicables (flip_rate = 1.000). Conclusion : « origin is a property of the production process, not an observable property of the text ».
- **Écarts, limites** : Préprint d'un auteur indépendant, non évalué par les pairs ; le basculement détaillé repose sur un document-exemple. DeepSeek l'appelle « étude russe » : elle porte sur des textes en russe.

### 26. ru-humanizer ⚠
- **Statut : partiellement vérifié**
- **DeepSeek dit** : Outil open source qui « réduit la saveur IA » (67 types de tics) ; ne vise pas à détecter.
- **Source réelle** : PyPI, ru-humanizer 3.32.0 (auteur Ilya Utov, licence MIT).
- **Ce qu'elle soutient** : « Сканер следов нейросети в русском тексте : балл чистоты 0-100, 21 жёсткий запрет, 67 признаков, факт-замок ». Règles calibrées sur 55 000 textes annotés, fonctionne hors ligne.
- **Écarts, limites** : C'est un détecteur de traces (score de pureté) autant qu'un outil de correction ; DeepSeek en déduit une demande de « polissage » : inférence non démontrée.

### 27. Député Tarbaev et l'étiquetage des suites de Gogol
- **Statut : vérifié**
- **DeepSeek dit** : En novembre 2026, Tarbaev réclame un label obligatoire pour les textes complétés par IA (suites des Âmes mortes).
- **Source réelle** : TASS via Parlamentskaïa Gazeta (Khava Kadieva), 10/11/2026 ; DumaTV, 10/11/2026 18:31.
- **Ce qu'elle soutient** : « Здесь, пожалуй, будет уместна обязательная маркировка: она позволит и технологии развиваться, и читателю видеть, где Гоголь, а где алгоритм. » (« Un étiquetage obligatoire serait ici approprié : il permet à la technologie de se développer et au lecteur de voir où est Gogol et où est l'algorithme. ») Sangadji Tarbaev, membre du Comité de la culture (« Nouveaux gens »). Contexte : suite du tome 2 des Âmes mortes produite par GigaChat (Sber).
- **Écarts, limites** : Prise de position, pas un projet de loi.

### 28. Lettre de députés au ministre sur Antiplagiat ⚠
- **Statut : partiellement vérifié**
- **DeepSeek dit** : Des députés ont écrit au ministre de l'Éducation pour faire inspecter Antiplagiat (faux positifs).
- **Source réelle** : Parlamentskaïa Gazeta (Dmitri Litvinov), « «Антиплагиат» предложили проверить на точность выявления ИИ », 11/05/2026.
- **Ce qu'elle soutient** : Leonid Slouïtski (LDPR) : « Алгоритм работает некорректно: он регулярно определяет самостоятельно написанные работы как сгенерированные нейросетью. (…) студенты упрощают свои курсовые или десятки раз переписывают их. » Lettre au ministre Valeri Falkov. Réponse d'Antiplagiat : le rapport est « un signal », pas un verdict.
- **Écarts, limites** : Un seul député (Slouïtski) et non « des députés » ; plainte politique, pas expertise.

### 29. Sénatrice « Altavaeva » ⚠
- **Statut : partiellement vérifié**
- **DeepSeek dit** : La vice-présidente de la commission de l'éducation du Conseil de la Fédération estime que « les travaux entièrement confiés à l'IA ne peuvent pas être considérés comme des travaux indépendants ».
- **Source réelle** : SenatInform (Olga Tsebrovskaïa), 21/05/2026.
- **Ce qu'elle soutient** : Le nom est Ekaterina Altabaeva, vice-présidente du Comité du Conseil de la Fédération sur la science, l'éducation et la culture. Texte : si un travail est « в значительной степени создана с помощью ИИ », on ne peut pas l'appeler travail autonome.
- **Écarts, limites** : Propos rapportés au style indirect, pas une citation ; « en grande partie » et non « entièrement » ; commission mal nommée.

### 30. Alexeï Ivanov : « laisser un robot boire de la vodka à ma place »
- **Statut : vérifié**
- **DeepSeek dit** : Il l'applique à l'écriture d'un roman par l'IA ; l'IA est une « chose morte » ; analogie de la photographie.
- **Source réelle** : RT-Online (Bella Akhatova), 20/11/2026 ; Rambler, 18/11/2026 (reprenant Rossiïskaïa Gazeta).
- **Ce qu'elle soutient** : « Не представляю, чтобы я «посадил» искусственный интеллект писать роман за себя. Для меня это удовольствие. Почему я должен уступать компьютеру? Это значит, робот за меня будет водку пить? Я пока сам справляюсь. » ; « искусственный интеллект - это какая-то мертвая вещь » ; il l'utilise pour « добывать и проверять фактуру » ; photo/peinture, enregistrement/opéra.
- **Écarts, limites** : L'URL rg.ru exacte n'a pas pu être ouverte (délai) ; vérifié sur deux reprises. Il dit aussi des romans policiers en série : « Сейчас их пишут литературные «негры». Ну будет писать робот. Какая разница? » (« Aujourd'hui des nègres littéraires les écrivent. Que ce soit un robot, quelle différence ? »), ce qui concède l'idée 1 de Christian.

### 31. Recteur de l'Institut littéraire Gorki
- **Statut : vérifié**
- **DeepSeek dit** : Pas de cours dédié à l'IA ; discussions informelles.
- **Source réelle** : Parlamentskaïa Gazeta (D. Litvinov), « Нейросети дописывают классиков… », 12/10/2026.
- **Ce qu'elle soutient** : Alexeï Varlamov : « У нас нет отдельного курса по искусственному интеллекту, а все обсуждения нейросетей пока находятся на уровне дискуссий в аудиториях между студентами и преподавателями. »
- **Écarts, limites** : Rien d'autre.

### 32. Soutenance orale en Russie
- **Statut : vérifié**
- **DeepSeek dit** : La soutenance orale comme test décisif est la position défendue en Russie.
- **Source réelle** : DumaTV, 28/05/2026 (TASS).
- **Ce qu'elle soutient** : Le vice-président de la Douma Boris Tchernychov (LDPR) soutient la position du ministre Falkov : l'accent doit passer du texte à la soutenance orale et à la compréhension ; il refuse que tout usage d'un réseau de neurones soit une infraction, car les systèmes numériques peuvent se tromper.
- **Écarts, limites** : Deux responsables ; pas de règle adoptée.

### 33. Politiques d'universités russes (pravojournal.ru) et vibe coding ⚠
- **Statut : partiellement vérifié**
- **DeepSeek dit** : Les universités russes autorisent généralement brainstorming, grammaire, débogage et interdisent la rédaction du texte final ou du code.
- **Source réelle** : E. V. Kouznetsova, « Этико-правовое регулирование ИИ в высшей школе », 2026, doi 10.46741/2713-2811.2026.33.1.002.
- **Ce qu'elle soutient** : Comparaison des politiques de 50 universités de divers pays ; les usages autorisés cités (brainstorming, plans, débogage) viennent surtout d'universités étrangères (Michigan, Carnegie Mellon, etc.).
- **Écarts, limites** : L'article note que les politiques russes publiques sont « peu nombreuses » et variées : la généralisation « les universités russes… » n'est pas soutenue.

---

## Occident

### 34. AI Act, article 50
- **Statut : vérifié**
- **DeepSeek dit** : L'AI Act impose un marquage lisible par machine des contenus générés.
- **Source réelle** : Règlement (UE) 2024/1689, art. 50 (ai-act-service-desk.ec.europa.eu) ; FAQ de la Commission européenne sur l'art. 50.
- **Ce qu'elle soutient** : Art. 50(2) : « Providers of AI systems (…) generating synthetic audio, image, video or text content, shall ensure that the outputs of the AI system are marked in a machine-readable format and detectable as artificially generated or manipulated. » Applicable depuis le 2 août 2026 ; délai de grâce jusqu'au 2 décembre 2026 seulement pour le marquage des systèmes déjà sur le marché.
- **Écarts, limites** : L'obligation pèse sur les fournisseurs de systèmes, pas sur les auteurs. Exemption pour les fonctions d'assistance « for standard editing ». Art. 50(4) : l'étiquetage des textes d'intérêt public ne s'applique pas lorsque le contenu « has undergone a process of human review or editorial control and where a natural or legal person holds editorial responsibility ». Argument pour Christian : la loi vise la responsabilité éditoriale.

### 35. « The Transparent Ghostwriter » (Zenodo)
- **Statut : vérifié**
- **DeepSeek dit** : L'absence de détection ne prouve pas l'absence d'IA ; se cacher crée une « spirale de dissimulation ».
- **Source réelle** : Ivan Zucconelli (chercheur indépendant), 2026, Zenodo DOI 10.5281/zenodo.18288116.
- **Ce qu'elle soutient** : « It is, in effect, an endless spiral of concealment. » (cycle détecteurs / outils d'humanisation) ; thèse : l'IA transparente est un « ghostwriter » légitime.
- **Écarts, limites** : Essai d'un chercheur isolé, non évalué. DeepSeek en fait « des chercheurs ».

### 36. Science and Technology Daily : filigrane et absence de preuve
- **Statut : vérifié**
- **DeepSeek dit** : L'absence de détection ne prouve pas l'absence d'IA.
- **Source réelle** : 《科技日报》, « 隐形水印上线，AI写作开始留痕 », 17/08/2026, sur kepu.cctv.cn.
- **Ce qu'elle soutient** : « 即便检测不到水印，也不能证明内容一定不是生成式AI产生的。 » ; cite l'AI Act art. 50 comme motif du filigrane de Claude et un préprint du 07/08/2026 qui invite à ne pas voir les filigranes comme un outil médico-légal.
- **Écarts, limites** : Article de seconde main (cite Business Insider, The Verge, TechCrunch, non rouverts).

### 37. Yale, Cornell et d'autres déconseillent les détecteurs
- **Statut : vérifié**
- **DeepSeek dit** : Yale, Cornell et d'autres universités déconseillent les détecteurs.
- **Source réelle** : Yale Poorvu Center (page Turnitin) ; Cornell Center for Teaching Innovation (mise à jour automne 2026) ; Inside Higher Ed (Kathryn Palmer), 05/08/2026.
- **Ce qu'elle soutient** : Yale : « The AI detection feature of Turnitin is currently disabled. » Cornell : ne pas s'appuyer « primarily on the outputs of AI-detection tools such as Pangram or GPTZero, which continue to be unreliable guides ». Inside Higher Ed : Yale, Vanderbilt, Johns Hopkins, Indiana « enact academic integrity policies that ban or discourage faculty reliance on AI-detection programs as the sole evidence ». École Kelley (Indiana) : « focus on designing assignments that encourage process, reasoning, and authentic engagement ».
- **Écarts, limites** : Les lignes exactes de DeepSeek manquent dans la copie lue : à recontrôler. La plupart parlent d'éviter d'en faire la seule preuve, non de proscription totale.

### 38. Chercheuse de Toulouse et « Regenerate response » (C&EN) ⚠
- **Statut : vérifié**
- **DeepSeek dit** : Une chercheuse en intégrité scientifique de Toulouse traque des « preuves irréfutables » ; le chercheur déclare : « C'est une course aux armements… une bataille perdue ».
- **Source réelle** : C&EN (Ananya Palivela), « Can we stop AI from flooding scientific journals? », 28/07/2026.
- **Ce qu'elle soutient** : Guillaume Cabanac (Université de Toulouse) cherche des « smoking guns » comme « Regenerate response » (« No researcher, no human would say that. »). La citation « I think [detection is] an arms race. . . it's ultimately probably a losing battle. » est de David Resnik, bioéthicien (NIEHS). Sous-titre : « AI detectors may never beat fraud. Changing how science rewards its researchers might be the only fix that does. »
- **Écarts, limites** : Cabanac est un homme (« chercheuse » est faux) ; la citation de la course aux armements n'est pas de lui.

### 39. Citation LinkedIn sur le vibe coding
- **Statut : vérifié**
- **DeepSeek dit** : « En logiciel, la valeur est le résultat… En écriture, la valeur est l'auteur. »
- **Source réelle** : Michael C. Bertoni, publication LinkedIn (environ 30/04/2026, page « 7 mo »).
- **Ce qu'elle soutient** : « In software, the value is the outcome. Does it work? Does it scale? Does it solve a problem? Nobody cares if you wrote every line. In writing, the value is the author. Your ideas Your voice Your perspective People aren't just buying the output. They're buying you. » Il ajoute : « I feel like this distinction is already collapsing. »
- **Écarts, limites** : Billet d'un particulier, pas une étude ; il annonce lui-même l'effondrement de la distinction.

### 40. KDE : règles sur les LLM ⚠
- **Statut : partiellement vérifié**
- **DeepSeek dit** : KDE a formalisé : usage acceptable si indistinguable de votre production ; « ne sois pas un proxy de viande » ; interdit les LLM pour commits, merge requests, réponses.
- **Source réelle** : TechPowerUp (Cpt.Jank), « KDE Begins Drafting AI Guidelines: Don't Be a Meat Proxy », 22/09/2026.
- **Ce qu'elle soutient** : Projet rédigé par Nate Graham : « nobody should know if you use an LLM » ; interdit les textes générés pour merge requests, messages de commit et réponses.
- **Écarts, limites** : Ce n'est qu'un brouillon (« The draft has yet to be finalized »), pas une règle formalisée.

### 41. Note ACM sur le vibe coding ⚠
- **Statut : partiellement vérifié**
- **DeepSeek dit** : Le vibe coding est accepté parce que le logiciel est évalué par tests, audits, maintenance.
- **Source réelle** : ACM Technology Policy Council, avis aux médias, 30/04/2026.
- **Ce qu'elle soutient** : Le document existe.
- **Écarts, limites** : Il dit le contraire : le vibe coding « often skips over core engineering practices » et « lacks key safeguards ». Il ne peut pas servir d'appui à l'idée d'acceptation fondée sur les tests.

### 42. PLOS Biology et Nature : IA permise pour l'édition, non comme auteur
- **Statut : vérifié**
- **DeepSeek dit** : Les grandes revues autorisent l'IA pour l'édition mais pas comme auteur, car elle ne peut être tenue responsable.
- **Source réelle** : Hoch & Clarke, « A scientific future shared with AI », PLOS Biology ; éditorial Nature Materials (s41563-026-02504-x).
- **Ce qu'elle soutient** : Nature : « We permit authors to use AI to edit their manuscripts… As AI cannot be held accountable for its output, we do not allow AI to be listed as an author. » ; l'édition par IA « can also lead to undesirable homogenization of style ». PLOS : « They did not forbid AI use, but they noted that AI tools should not be listed as authors and called for transparent disclosure, ethical use and author accountability. »
- **Écarts, limites** : Bonne concordance ; nuance de Nature sur l'homogénéisation à signaler.

### 43. Pangram : 0,01 % de faux positifs et détection de l'assistance IA
- **Statut : vérifié**
- **DeepSeek dit** : Pangram revendique environ 0,01 % de faux positifs et distingue modifications légères et réécritures modérées.
- **Source réelle** : Pangram, blog « Pangram 3.0 » (Max Spero, 11/12/2025) ; page « Is Pangram accurate ? ».
- **Ce qu'elle soutient** : « Pangram 的目标误报率为 0.01%，即 1 in 10,000 », taux observé de 0,009 % sur Pangram 4.1 (781 981 documents humains) ; catégories « Lightly AI-Assisted » et « Moderately AI-Assisted ». Poésie : 0,078 % (le plus élevé).
- **Écarts, limites** : Mesures du fournisseur lui-même. Cas réel qui les nuance : Pangram a jugé 100 % IA une nouvelle humaine (Nazir).

---

## Études techniques

### 44. Paraphrase adversariale (NeurIPS 2025)
- **Statut : vérifié**
- **DeepSeek dit** : Réduction du taux de détection de 64,49 % (RADAR), 98,96 % (Fast-DetectGPT), moyenne 87,88 %.
- **Source réelle** : Cheng, Sadasivan, Saberi, Saha, Feizi, « Adversarial Paraphrasing: A Universal Attack for Humanizing AI-Generated Text », NeurIPS 2025 (DOI 10.52202/085713-1588).
- **Ce qu'elle soutient** : « reduces T@1%F by 64.49% on RADAR and a striking 98.96% on Fast-DetectGPT (…) average T@1%F reduction of 87.88% under the guidance of OpenAI-RoBERTa-Large ». La simple paraphrase augmente T@1%F de 8,57 % (RADAR) et 15,03 % (Fast-DetectGPT).
- **Écarts, limites** : « Taux de détection » = taux de vrais positifs à 1 % de faux positifs (T@1%F). Attaque guidée par un détecteur, avec baisse « mostly slight » de la qualité du texte ; le résumé ne précise pas si ces pourcentages sont relatifs ou en points.

### 45. Humaniseurs et étude de Notre-Dame (Franceinfo)
- **Statut : vérifié**
- **DeepSeek dit** : 96 % des textes IA humanisés échappent à la détection ; l'auteur qui corrige son texte est signalé comme artificiel.
- **Source réelle** : franceinfo (Olivier Lascar), chronique « Nouveau monde », 04/10/2026.
- **Ce qu'elle soutient** : « il suffit de passer des textes d'IA dans un logiciel de réécriture « humanisante » pour que 96 % d'entre eux glissent sous le radar » ; « un auteur qui fait simplement lisser son propre texte par l'IA est repéré (…) dans la majorité des cas » ; « le candide se fait attraper, pas le truand ».
- **Écarts, limites** : L'étude de Notre-Dame n'a pas été ouverte (source secondaire ; détecteur antérieur à la dernière version de Pangram).

### 46. MIT News : détecteur commercial à 27 %
- **Statut : vérifié**
- **DeepSeek dit** : Un détecteur commercial n'identifie que 27 % des textes déguisés ; la nouvelle méthode, 93 %.
- **Source réelle** : MIT News (Adam Zewe), « Helping AI text detectors keep up with changing conditions », 18/11/2026.
- **Ce qu'elle soutient** : « a commercial detector could only identify about 27 percent of AI-generated text that had been disguised, while the new approach achieved 93 percent accuracy » ; équipe MIT et Cornell Tech (Kevin Ren, Manish Raghavan, Nikhil Garg), adaptation au moment du test.
- **Écarts, limites** : La citation « arms race… losing battle » n'est pas du MIT mais de C&EN.

### 47. Boucle « génération → confrontation → réduction → nouvelle détection »
- **Statut : vérifié**
- **DeepSeek dit** : Les plateformes qui rédigent par IA proposent aussi la réduction du taux d'IA.
- **Source réelle** : 中国社会科学网 (cssn.cn), « 技术突围：直面AI写作与查重的博弈 », 27/09/2026, signé par un professeur de l'Université des sciences et technologies de Pékin.
- **Ce qu'elle soutient** : « AI写作与查重形成“生成→对抗→降重→再检测”的技术博弈闭环 » ; plateformes qui vendent écriture, contrôle et « 降重 ». Recommande de passer de « 抓文本造假 » à « 保障研究过程真实透明 » et de n'utiliser la détection que comme indice préalable.
- **Écarts, limites** : Éditorial d'idées, sans données chiffrées.

---

## Sources ajoutées (non citées par DeepSeek)

- Xinhua, « As Chinese universities use AI detectors to screen theses, questions arise over accuracy », 23/11/2026.
- Ministère de l'Éducation (via l'Association chinoise des grades), « 规范研究生学位论文与实践成果中人工智能工具使用指南 », 14/05/2026.
- Commonwealth Foundation, « 2026 Commonwealth Short Story Prize Update », 22/06/2026 ; The Guardian, 01/07/2026.
- Anthropic, « How Claude's text watermarking works » (août 2026) : « Light editing probably won't remove the watermark completely; a complete rewrite where every word is replaced will. In the latter case, of course, it's arguable whether the text can any longer be described as AI-generated. » ; « A watermark can only determine that Claude was likely involved with the content at some point. It cannot distinguish "Claude wrote this" from "Claude heavily edited this." »
- Antiplagiat, communiqués du 26/03, 09/07 et 17/07/2026 ; Commission européenne, FAQ sur l'article 50 ; avis du Sichuan (09/04/2025) ; principes directeurs de Tsinghua (novembre 2025).

## Synthèse

### Solide et citable
1. Le suivi du processus : lignes directrices du ministère chinois (14/05/2026, art. 7 et 8), Antiplagiat 2.0 (pilote dans 20 universités, 26/03/2026), Xinhua (23/11/2026), Commonwealth Foundation (22/06/2026).
2. La course entre détection et maquillage : NeurIPS 2025 (Cheng et al.), MIT News (18/11/2026), Franceinfo (04/10/2026), C&EN (28/07/2026), Xu Ben (06/11/2026).
3. Les faux positifs réels : Xinhua (Zhu Ziqing et Lu Xun à plus de 80 %), Pangram contre Jamir Nazir, plainte de Slouïtski (11/05/2026).
4. Le cadre juridique : AI Act art. 50 (fournisseurs, exemptions, responsabilité éditoriale).
5. L'étude arXiv russe sur l'emphase (03/08/2026), avec la réserve « préprint d'un chercheur indépendant ».

### À écarter ou à corriger avant toute citation
- « Stankova » (cas réel : Jamir Nazir).
- « Le seul manquement moral est de dissimuler » attribué à Chen Qiufan (c'est la Charte, art. 4).
- La chercheuse de Toulouse (c'est Guillaume Cabanac) et la « bataille perdue » (c'est David Resnik).
- Les règles de KDE présentées comme formalisées (brouillon) ; la note ACM sur le vibe coding (elle met en garde) ; CNKI « textes mixtes homme-machine » (textes mixtes chinois-anglais) ; l'« étude de l'ISP RAS » (auteurs de l'ITMO) ; « des députés » (un seul) ; « Altavaeva » (Altabaeva) ; Shi Kan « refuse la coécriture » (il vise les poèmes générés soumis).
- Non vérifiés : Zhuque (déploiements), Tsinghua ingénieurs/humanités, DOI ACM, KPRF et « travail aliéné ».

### Ce qui sert le plus l'argument de Christian
- **Tracer le processus plutôt que marquer le produit** : ministère chinois (art. 8 : soutenance avec interrogation sur l'usage de l'IA et preuves traçables), Antiplagiat 2.0, Commonwealth Foundation (brouillons horodatés plutôt qu'un second algorithme), chinawriter 27/08/2026 (« remonter à la manière dont l'œuvre a été écrite »).
- **Course stérile** : NeurIPS 2025, MIT, Xu Ben (« trois fois la même chose… la comédie »), cssn.cn (boucle génération/réduction), Antiplagiat lui-même (« тупиковый путь »).
- **Contre le filigrane de Fitoussi** : Anthropic reconnaît qu'un filigrane ne distingue pas « Claude a écrit » de « Claude a fortement édité » et qu'il disparaît en cas de réécriture complète ; l'art. 50 de l'AI Act exempte l'édition assistée et les textes sous responsabilité éditoriale.
- **Idée 1 de Christian** (« où est le problème si le lecteur ne détecte pas ? ») : Ivanov concède pour les romans policiers en série « Ну будет писать робот. Какая разница? » ; Xu Ben : ce qui compte, c'est que les questions et les jugements soient les vôtres.
