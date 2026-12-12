# Stellarium: språkfel i svensk översättning

**Granskningsdatum:** 2026-12-12  
**Språk:** svenska  
**Projektets versionsvillkor:** Stellarium 26.3 släpptes 2026-09-28, inom 24-månadersgränsen. [Release 26.3](https://github.com/Stellarium/stellarium/releases/tag/v26.3).

## Omfattning

Rapporten sammanställer språkfel och översättningar som korrigerades i de granskade svenska strängarna på Transifex: Stellarium Core (118 granskningsbara rader) och Planetary Features (batch 021–089, 3 450 rader). Samtliga 3 568 poster lästes rad för rad, markerades som granskade och verifierades genom API-avläsning. Core fick 42 ändringar och Planetary Features 715; totalt **757 översättningar korrigerades**. 18 022 Planetary Features-rader återstår. Ändringarna har sparats i Transifex, backupen och svensk TMX.

Rapporten omfattar de granskade raderna, inte alla språk eller alla strängar i Stellarium. Vid rapporttillfället återstår 18 022 ogranskade Planetary Features-strängar. Ytterligare 88 Core-strängar är stjärnbildsnamn som skjutits upp enligt tidigare instruktion.

## Översikt per resurs

| Resurs/batch | Granskade | Korrigerade |
|---|---:|---:|
| Core, icke-stjärnbildsnamn | 118 | 42 |
| Planetary Features 021 | 50 | 18 |
| Planetary Features 022 | 50 | 16 |
| Planetary Features 023 | 50 | 27 |
| Planetary Features 024 | 50 | 16 |
| Planetary Features 025 | 50 | 21 |
| Planetary Features 026 | 50 | 17 |
| Planetary Features 027 | 50 | 13 |
| Planetary Features 028 | 50 | 20 |
| Planetary Features 029 | 50 | 21 |
| Planetary Features 030 | 50 | 18 |
| Planetary Features 031 | 50 | 23 |
| Planetary Features 032 | 50 | 23 |
| Planetary Features 033 | 50 | 20 |
| Planetary Features 034 | 50 | 20 |
| Planetary Features 035 | 50 | 18 |
| Planetary Features 036 | 50 | 20 |
| Planetary Features 037 | 50 | 12 |
| Planetary Features 038 | 50 | 14 |
| Planetary Features 039 | 50 | 17 |
| Planetary Features 040 | 50 | 18 |
| Planetary Features 041 | 50 | 18 |
| Planetary Features 042 | 50 | 14 |
| Planetary Features 043 | 50 | 16 |
| Planetary Features 044 | 50 | 11 |
| Planetary Features 045 | 50 | 22 |
| Planetary Features 046 | 50 | 12 |
| Planetary Features 047 | 50 | 13 |
| Planetary Features 048 | 50 | 7 |
| Planetary Features 049 | 50 | 4 |
| Planetary Features 050 | 50 | 3 |
| Planetary Features 051 | 50 | 9 |
| Planetary Features 052 | 50 | 1 |
| Planetary Features 053 | 50 | 2 |
| Planetary Features 054 | 50 | 1 |
| Planetary Features 055 | 50 | 0 |
| Planetary Features 056 | 50 | 3 |
| Planetary Features 057 | 50 | 3 |
| Planetary Features 058 | 50 | 6 |
| Planetary Features 059 | 50 | 3 |
| Planetary Features 060 | 50 | 5 |
| Planetary Features 061 | 50 | 4 |
| Planetary Features 062 | 50 | 7 |
| Planetary Features 063 | 50 | 9 |
| Planetary Features 064 | 50 | 4 |
| Planetary Features 065 | 50 | 9 |
| Planetary Features 066 | 50 | 10 |
| Planetary Features 067 | 50 | 5 |
| Planetary Features 068 | 50 | 6 |
| Planetary Features 069 | 50 | 2 |
| Planetary Features 070 | 50 | 2 |
| Planetary Features 071 | 50 | 5 |
| Planetary Features 072 | 50 | 6 |
| Planetary Features 073 | 50 | 5 |
| Planetary Features 074 | 50 | 3 |
| Planetary Features 075 | 50 | 7 |
| Planetary Features 076 | 50 | 3 |
| Planetary Features 077 | 50 | 3 |
| Planetary Features 078 | 50 | 6 |
| Planetary Features 079 | 50 | 3 |
| Planetary Features 080 | 50 | 13 |
| Planetary Features 081 | 50 | 3 |
| Planetary Features 082 | 50 | 1 |
| Planetary Features 083 | 50 | 2 |
| Planetary Features 084 | 50 | 4 |
| Planetary Features 085 | 50 | 3 |
| Planetary Features 086 | 50 | 7 |
| Planetary Features 087 | 50 | 22 |
| Planetary Features 088 | 50 | 16 |
| Planetary Features 089 | 50 | 20 |
| **Totalt** | **3568** | **757** |

## Korrigerade språkfel, rad för rad

Följande tabell innehåller varje granskad rad där den svenska måltexten ändrades. Rader med oförändrad måltext är verifierade men finns inte i felinventeringen. `ID` är Transifex-strängens hash.

| Resurs/batch | ID | Källtext | Tidigare svenska | Granskad svenska |
|---|---|---|---|---|
| Core | `78fad39c1dfa4213aa9444b0156a8f07` | Legend | other: Legend | other: Teckenförklaring |
| Core | `7677463e4571652ce56b58aff72b5b03` | In this skyculture, it lies within the area of | other: I den här himmelskulturen ligger den inom arean | other: I den här himmelskulturen ligger den inom området för |
| Core | `afbf0afe39ea60e18d5e75c0b6e50c54` | Current time | other: Nuvarande tid | other: Aktuell tid |
| Core | `8d65716cc7b3c26c122c831bc535ee2f` | Exploration and Selection | other: Utforskning och selektering | other: Utforskning och urval |
| Core | `d299b0321a32a7bea3848f62cd732b64` | Voice output of constellation | other: Uppläsarröst för stjärnbilder | other: Uppläsning av stjärnbildens namn |
| Core | `799aa9f09da6571022f2dc55d7aaa49c` | Failed to parse index.json: %1 | other: Misslyckades med att läsa index.json: %1 | other: Det gick inte att tolka index.json: %1 |
| Core | `b02e3e61d78b7055a6df07cd55710ec7` | The following top-level sections in description.md were not recognized and have been merged into the description. Please review and move their content to a suitable section:<br><br>%1 | other: Följande toppnivåsektioner av description.md kändes inte igen och har slagits samman med beskrivningen. Vänligen granska och flytta dess innehåll till lämplig sektion:<br><br>%1 | other: Följande avsnitt på toppnivå i description.md kändes inte igen och har slagits samman med beskrivningen. Granska dem och flytta innehållet till lämpligt avsnitt:<br><br>%1 |
| Core | `df26e1e1128ad0b43bb1e4592c1d4c00` | The sky culture description is not complete. The following fields are not filled correctly:<br> | other: Himmelskulturens beskrivning är inte färdigställd. Följande fält har inte fyllts i korrekt:<br> | other: Himmelskulturens beskrivning är inte fullständig. Följande fält är felaktigt eller ofullständigt ifyllda:<br> |
| Core | `5b0ad067b1895e7376d0e607dce5e415` | The sky culture territory is not complete. Please digitize at least one polygon in geographical location tab. | other: Himmelskulturens territorium är inte färdigställt. Vänligen rita ut åtminstone en polygon i fliken "geografisk plats". | other: Himmelskulturens område är inte fullständigt. Rita minst en polygon på fliken Geografisk plats. |
| Core | `21322be51bb86cc3cfe6e09be184db79` | The star identifier must be a HIP number (e.g. 1234 or HIP 1234 A) or a Gaia DR3 ID (e.g. Gaia DR3 1234567890). | other: Stjärnidentifieraren måste vara ett HIP-nummer (t.ex. 1234 eller HIP 1234 A) eller ett Gaia DR3-ID (t.ex. Gaia DR3 1234567890). | other: Stjärnans identifierare måste vara ett HIP-nummer (t.ex. 1234 eller HIP 1234 A) eller ett Gaia DR3-ID (t.ex. Gaia DR3 1234567890). |
| Core | `0700c816fe420d4992e967e7d49b9853` | The "English" field is required. | other: Fältet "engelska" måste fyllas i. | other: Du måste fylla i fältet ”engelska”. |
| Core | `221f0091a662c818a5514a5215ff3923` | Do you still want to save this entry? | other: Vill du fortfarande spara denna post? | other: Vill du spara posten ändå? |
| Core | `c3a7e0a2693cccdc4a877c7ac2d29329` | No object is currently selected in Stellarium. | other: Inget objekt är för närvarande valt i Stellarium. | other: Inget objekt är valt i Stellarium just nu. |
| Core | `54e1515b4111d9f86477ccc867497c01` | Controls:<br>LMB / RMB: Set a new vertex for the active polygon<br>SHIFT + LMB / MMB: Navigate the Map<br>Double RMB: Save the active polygon<br>CTRL + Z / DELETE: Remove the last point of the active polygon<br>ESC: Remove all points of the active polygon<br>Scroll UP / DOWN: Zoom in / out of the map<br>CTRL + Scroll: Fine grained zoom | other: Kontroller:<br>Vänster / höger musknapp: Välj ett nytt hörn på aktiv polygon<br>Shift + vänster / höger musknapp: Navigera i kartan<br>Dubbelklick på höger musknapp: Spara aktiv polygon<br>Ctrl + Z / Delete: Ta bort föregående punkt på aktiv polygon<br>Esc: Ta bort alla punkter på aktiv polygon<br>Scrolla upp / ner: Zooma in / ut i kartan<br>Ctrl + scrolla: Finzoomning | other: Kontroller:<br>Vänster/höger musknapp: Ange en ny toppunkt för den aktiva polygonen<br>SKIFT + vänster musknapp/mittenknapp: Navigera på kartan<br>Dubbelklicka med höger musknapp: Spara den aktiva polygonen<br>CTRL + Z/DELETE: Ta bort den aktiva polygonens senaste punkt<br>ESC: Ta bort alla punkter i den aktiva polygonen<br>Rulla uppåt/nedåt: Zooma in/ut på kartan<br>CTRL + rullning: Finjustera zoomningen |
| Core | `6760c77a9d20dc1ec7972fd6577ca675` | The sky culture directory is a symbolic link. Exporting to symbolic links is not supported. Resolve the link before exporting. | other: Himmelskulturens katalog är en symbolisk länk. Det går inte att exportera till symboliska länkar. Följ länken före exporten. | other: Himmelskulturens katalog är en symbolisk länk. Export till symboliska länkar stöds inte. Lös upp länken innan du exporterar. |
| Core | `b12cab7d975f7177d8c14cd658030afe` | Failed to write index.json. | other: Det gick inte att skriva index.json. | other: Det gick inte att skriva till index.json. |
| Core | `cf1d7a74249b95a3aa1939af69f8e460` | Failed to create GeoJSON document for sky culture. | other: Misslyckades att skapa GeoJSON-dokument för himmelskultur. | other: Det gick inte att skapa ett GeoJSON-dokument för himmelskulturen. |
| Core | `7166f0eab3e8d0d4ce59594deb35eb2e` | Failed to open territory.geojson for writing. | other: Misslyckades att öppna territory.geojson för skrivning. | other: Det gick inte att öppna territory.geojson för skrivning. |
| Core | `de4c36ab4196ea0c932f40e00fa333d1` | Failed to write territory.geojson. | other: Det gick inte att skriva territory.geojson. | other: Det gick inte att skriva till territory.geojson. |
| Core | `2274ecca8985a833fcd0e545a5e6195c` | Failed to replace the existing sky culture and could not restore it. The original sky culture is at %1, the new export is at %2. | other: Det gick inte att ersätta den befintliga himmelskulturen och den kunde inte återställas. Den ursprungliga himmelskulturen finns på %1 och den nya exporten på %2. | other: Det gick inte att ersätta eller återställa den befintliga himmelskulturen. Originalet finns på %1 och den nya exporten på %2. |
| Core | `5ab4a736d6fd642b37698dc94535e5e6` | Sky culture exported successfully to %1 | other: Himmelskulturen exporterades till %1 | other: Himmelskulturen har exporterats till %1 |
| Core | `460c25b360f3c35342daba6b9d874b29` | The original sky culture was backed up to %1 | other: Den ursprungliga himmelskulturen säkerhetskopierades till %1 | other: Originalet säkerhetskopierades till %1 |
| Core | `b68818d251e9a5f2b130bd5c554f952f` | Translation of the name’s meaning. This is translated to users’ language. | other: Översättning på namnets betydelse. Detta översätts till användarens språk. | other: Översättning av namnets betydelse. Den visas på användarens språk. |
| Core | `80d39cb50cf262933bd828c2cf8a92a6` | Identifier of the constellation. Do not include 'CON' or the sky culture name. | other: Stjärnbildens identifierare. Inkludera inte 'CON' eller himmelskulturens namn. | other: Stjärnbildens identifierare. Ta inte med ”CON” eller himmelskulturens namn. |
| Core | `05d453b4976f5b6271ba6c0e64cf465b` | Native name: | other: Inhemskt namn: | other: Namn på originalspråket: |
| Core | `5c7aa2219b70553604262254ebdf08e8` | Latin-character based transliteration/pronunciation aid, e.g. Pinyin for Chinese. | other: Translitterering baserade på latinska alfabetet som används för att utläsa uttal, t.ex. pinyin för kinesiska. | other: Vägledning för uttal eller translitterering med latinska tecken, t.ex. pinyin för kinesiska. |
| Core | `aa74b5b13c363e7801e3a5c9e1351dbe` | Scientific Latin-character based transliteration where applicable. This is not translatable or adaptable to user language conventions, but may include extended diacritics. | other: Vetenskaplig translitterering baserad på latinska alfabetet som används där möjlighet finns. Detta är inte översättningsbart eller anpassningsbart för enskilt tycke, men kan inkludera utökade diakritiska tecken. | other: Vetenskaplig translitterering med latinska tecken där det är tillämpligt. Den ska inte översättas eller anpassas efter användarens språkkonventioner, men kan innehålla utökade diakritiska tecken. |
| Core | `50aef5bfac595a42f5a0dc372d0cfd6b` | Pronunciation in the International Phonetic Alphabet. This is not translatable or adaptable to user language conventions. | other: Uttal i det internationella fonetiska alfabetet (IPA). Detta är inte översättningsbart eller anpassningsbart för enskilt tycke. | other: Uttal med det internationella fonetiska alfabetet (IPA). Det ska inte översättas eller anpassas efter användarens språkkonventioner. |
| Core | `0b25e105cee6214015df60ed1d3d013b` | English | other: Engelska | other: Engelskt |
| Core | `84b7458a575128836118e94217665427` | Native | other: Inbyggd | other: Originalspråkligt |
| Core | `878d69be308aa8c4e8dfbf5d26b761c4` | Pronounce | other: Uttal | other: Uttala |
| Core | `499bd66ecf841532a47c8913e0be3456` | Fill Type, Identifier and English name from the currently selected object | other: Filtyp, identifierare och engelskt namn från nuvarande valt objekt | other: Hämta typ, identifierare och engelskt namn från det valda objektet |
| Core | `d471fa541cb791583a81300b3b02c73c` | Native: | other: Ursprungligt: | other: Originalspråk: |
| Core | `20f0b6a1b2917a8d8be148b5b082479a` | Latin-character pronunciation guide (e.g. Pinyin) | other: Uttal med latinska bokstäver (t.ex. pinyin) | other: Uttalsguide med latinska tecken (t.ex. pinyin) |
| Core | `53b710f36869f46f906bf013cb435854` | Scientific transliteration (e.g. Wylie for Tibetan) | other: Vetenskaplig translitterering (t.ex. Wylie eller tibetansk) | other: Vetenskaplig translitterering (t.ex. Wylie för tibetanska) |
| Core | `be3d0b21751fe8590414b383d961a477` | Comma-separated reference numbers (e.g. 1, 3, 5) | other: Komma-separerade referensnummer (t.ex. 1, 3, 5) | other: Kommaseparerade referensnummer (t.ex. 1, 3, 5) |
| Core | `c85f69b18dc7e7a8e5e3e25516356ea6` | Visible (planets only): | other: Synliga (endast planeter): | other: Synlighet (endast planeter): |
| Core | `aad4f1b47fba4cf990a0e5e955272589` | Number of digitized polygons: | other: Antal utritade polygoner: | other: Antal digitaliserade polygoner: |
| Core | `c1168395a1a49d69ab9269ce047fa581` | Hide the plugin to resume later or close it without saving the sky culture? | other: Göm insticksprogrammet för att fortsätta senare, eller stäng ner det utan att spara himmelskulturen? | other: Dölj insticksmodulen för att fortsätta senare, eller stäng den utan att spara himmelskulturen? |
| Core | `25e21b839a60a92d9ca7c1db4f368b0c` | Hide editor | other: Göm redigerare | other: Dölj redigeraren |
| Core | `159e54e9c170329b345b95028c6c459c` | Don't close | other: Stäng inte ner | other: Stäng inte |
| Core | `d7f9e0286efff052c2d20f274bfdb3d8` | a surface feature | other: ett ytkännetecken | other: en ytformation |
| Planetary Features 021 | `7d733649344716426a019f28877b5751` | In Celtic mythology, one of the four cities of the Tuatha Dé Danann (Dana) people. | other: I keltisk mytologi en av de fyra städerna i Tuatha Dé Danann-folket (Dana). | other: En av Tuatha Dé Dananns fyra städer i keltisk mytologi. |
| Planetary Features 021 | `8543285bca02f98aaec4db1f92e11ea8` | Place on Crete where Zeus brought Europa. | other: Plats på Kreta där Zeus förde Europa. | other: Platsen på Kreta dit Zeus förde Europa. |
| Planetary Features 021 | `10b178cc3b78bf0b938dcefaad1bc8e5` | Where the cow led Cadmus before it stopped at the site of Thebes. | other: Dit ledde kossan Cadmus innan den stannade vid platsen för Thebe. | other: Platsen dit kon ledde Kadmos innan den stannade där Thebe senare grundades. |
| Planetary Features 021 | `3a6a97b3bb3fb472e6ce6796ccb41c05` | Land named for Cilix on his search for Europa. | other: Land uppkallat efter Cilix på hans jakt efter Europa. | other: Land som fick namn efter Cilix under hans sökande efter Europa. |
| Planetary Features 021 | `a97192442cf08d276bdac285195346ad` | Where the cow lead Cadmus before it stopped at the site of Thebes. | other: Vart ledde kon Cadmus innan den stannade vid platsen för Thebe. | other: Platsen dit kon ledde Kadmos innan den stannade där Thebe senare grundades. |
| Planetary Features 021 | `47fa7370e4ad0a3d335c3017f4f70c09` | Another name for Tyre; where Europa was born. | other: Ett annat namn för Tyrus; där Europa föddes. | other: Ett annat namn på Tyrus, där Europa föddes. |
| Planetary Features 021 | `9684241b6aea5d2bbd8c45da403e95f6` | Stone rows in France (Carnac, Brittany). | other: Stenrader i Frankrike (Carnac, Bretagne). | other: Stenrader vid Carnac i Bretagne, Frankrike. |
| Planetary Features 021 | `78c3890d2a2b26f78da1ef1e5d60cc66` | Stone row in County Cork, Ireland. | other: Stenrad i County Cork, Irland. | other: Stenrad i grevskapet Cork på Irland. |
| Planetary Features 021 | `9a99b70b25dfaa432ce17220eeb6f436` | Stone row in County Kerry, Ireland. | other: Stenrad i County Kerry, Irland. | other: Stenrad i grevskapet Kerry på Irland. |
| Planetary Features 021 | `f373914b7893b2caf3115f0165228a59` | Tyre | other: Däck | other: Tyros |
| Planetary Features 021 | `43b95092cd198af3255433ae18085005` | In Greek mythology, warriors who sprouted from the dragon's teeth sewn by Athene, ancestors of the Thebans. | other: I den grekiska mytologin, krigare som växte fram ur draktänderna som Athene sytt, förfäder till Thebanerna. | other: Krigare i grekisk mytologi, födda ur draktänder som Atena sådde; förfäder till det tebanska folket. |
| Planetary Features 021 | `e6443d578a954aabc55157ab37cda980` | Survivor of the men Cadmus sowed with dragon's teeth, a founder of Thebes. | other: Överlevande av de män som Cadmus sådde med draktänder, en av grundarna av Thebe. | other: En av männen som Kadmos sådde draktänder och som överlevde; en av grundarna av Thebe. |
| Planetary Features 021 | `163734756656cef27630ce716e7d0204` | Greek; Europa's father. | other: Grek; Europas far. | other: Grekisk mytologisk gestalt; Europas far. |
| Planetary Features 021 | `e9cba5f19c4bf73146919233943a9daa` | Son of Phoenix, nephew of Europa. | other: Son till Phoenix, brorson till Europa. | other: Son till Phoenix och Europas brorson. |
| Planetary Features 021 | `5176fec5605a77438588dfa699e6b770` | Greek; Europa's husband after Zeus. | other: Grek; Europas make efter Zeus. | other: Grekisk mytologisk gestalt; Europas make efter Zeus. |
| Planetary Features 021 | `9d18f84d774df39cad4f399a58b13c69` | Greek; son of Phoenix, nephew of Europa. | other: Grek; son till Phoenix, brorson till Europa. | other: Grekisk mytologisk gestalt, son till Phoenix och Europas brorson. |
| Planetary Features 021 | `6d1e8e7716d1d5b8bb4e456e217b2ce8` | In Greek mythology, son of Europa and Poseidon who could walk on water. | other: I den grekiska mytologin son till Europa och Poseidon som kunde gå på vatten. | other: Son till Europa och Poseidon som enligt grekisk mytologi kunde gå på vatten. |
| Planetary Features 021 | `a2260dea834dda1b201ef1545209b970` | Son of Minos in Greek mythology. | other: Son till Minos i den grekiska mytologin. | other: Son till Minos i grekisk mytologi. |
| Planetary Features 022 | `bc154f568840d430179df6b3c487a9fe` | Wife of Cadmus. | other: Fru till Cadmus. | other: Hustru till Kadmos. |
| Planetary Features 022 | `b150f13860808ef2b4eb9c64b1aec96b` | Survivor of the men Cadmus sowed with the dragon's teeth; a founder of Thebes. | other: Överlevande av de män som Cadmus sådde med drakens tänder; en av grundarna av Thebe. | other: En av männen som överlevde när Kadmos sådde drakens tänder; en av grundarna av Thebe. |
| Planetary Features 022 | `28b38d34ee771811b383affe5fc41a29` | Greek; Agenor's mother. | other: Grekisk; Agenors mor. | other: Grekisk mytologisk gestalt; Agenors mor. |
| Planetary Features 022 | `ceb43e39a8710645a3ac8cec8c66ace8` | Greek; brother of Europa. | other: Grek; bror till Europa. | other: Grekisk mytologisk gestalt; Europas bror. |
| Planetary Features 022 | `a65a1f9478e3444f7fc44635bc7cf7ce` | Phoenix Linea | other: Phoenix Linea | other: Foinix Linea |
| Planetary Features 022 | `3f22a1d4b187b26fcd564645d96dc078` | Phoenician name for Athene. | other: Feniciskt namn för Athene. | other: Feniciskt namn på Atena. |
| Planetary Features 022 | `be5b8a781dc54c5985e98f21fc010612` | Greek; survivor of the men Cadmus sowed with the dragon's teeth; a founder of Thebes. | other: Grek; överlevande av de män som Cadmus sådde med drakens tänder; en av grundarna av Thebe. | other: Grekisk mytologisk gestalt; en av männen som överlevde när Kadmos sådde drakens tänder och en av grundarna av Thebe. |
| Planetary Features 022 | `70fed49e94e721a3e245c3a26551e81d` | Peninsula between Black and Marmara Seas, where Phineus sought Europa. | other: Halvön mellan Svarta havet och Marmarasjön, där Phineus sökte Europa. | other: Halvön mellan Svarta havet och Marmarasjön där Phineus sökte efter Europa. |
| Planetary Features 022 | `80075f71a396c94013b93153d7dff093` | Europa's mother. | other: Europas mamma. | other: Europas mor. |
| Planetary Features 022 | `c4bf69d2ee5017da9e1ef55cdca54cb4` | Greek; another name for Telephassa. | other: Grekiska; ett annat namn för Telephassa. | other: Grekisk mytologisk gestalt; ett annat namn på Telephassa. |
| Planetary Features 022 | `335e1a75f68e77089a7f254401d417b4` | Greek; Agenor's twin brother. | other: Grek; Agenors tvillingbror. | other: Grekisk mytologisk gestalt; Agenors tvillingbror. |
| Planetary Features 022 | `30420e040da747c852f574dbf0213a6f` | Cadmus Linea | other: Cadmus Linea | other: Kadmos Linea |
| Planetary Features 022 | `70fd2ed095659fc2e0e8508b74fb2efd` | Father of Asterius. | other: Fader till Asterius. | other: Far till Asterius. |
| Planetary Features 022 | `4e78220c1f63418f988e77fe60122d8d` | In Greek mythology, survivors of the men Cadmus sowed with dragon's teeth. | other: I grekisk mytologi, överlevande från de män som Cadmus sådde med draktänder. | other: Enligt grekisk mytologi en av männen som överlevde när Kadmos sådde drakens tänder. |
| Planetary Features 022 | `cfa50ff9d14441cf72a0fd2efa0b4c4a` | Stone row in Brittany, France. | other: Stenrad i Bretagne, Frankrike. | other: Stenrad i Bretagne i Frankrike. |
| Planetary Features 022 | `a1b2ac4fcd81800bd7a7f5b7ac94d208` | The nephew of Europa, in Greek mythology. | other: Europas brorson i den grekiska mytologin. | other: Europas brorson i grekisk mytologi. |
| Planetary Features 023 | `10584493602587a6b7043c34faffa797` | Daughter of Idmon of Colophon in Greek mythology, who challenged the goddess Athena in a weaving contest. | other: Dotter till Idmon av Kolofon i den grekiska mytologin, som utmanade gudinnan Athena i en vävtävling. | other: Dotter till Idmon från Kolofon i den grekiska mytologin, som utmanade gudinnan Atena i en vävtävling. |
| Planetary Features 023 | `2a965763ff165228df0fa39fd00c811e` | Castalia Macula | other: Castalia Macula | other: Kastalia Macula |
| Planetary Features 023 | `24551b6f41d25d16a7761d8f9d46cbdc` | Greek; spring where Cadmus, brother of Europa, killed the dragon. | other: Grekisk; källa där Cadmus, bror till Europa, dödade draken. | other: Grekisk mytologisk plats där Kadmos, Europas bror, dödade draken. |
| Planetary Features 023 | `10d61e5a10ebbf617a5e43c663acf440` | Boeotia Macula | other: Boeotia Macula | other: Boiotien Macula |
| Planetary Features 023 | `82a6e4b26a6fa39db8e474deafb6e228` | Place where Cadmus led cow before it stopped at site of Thebes. | other: Plats där Cadmus ledde kossan innan den stannade vid platsen för Thebe. | other: Plats där Kadmos ledde kon innan den stannade där Thebe senare grundades. |
| Planetary Features 023 | `3ce3937e663b792374e5d88c4aa02891` | Greek; place where Cadmus stopped in his search for Europa. | other: Grekisk; plats där Cadmus stannade upp i sitt sökande efter Europa. | other: Grekisk mytologisk plats där Kadmos stannade under sökandet efter Europa. |
| Planetary Features 023 | `4bc09115e137cd35cd8465f3434f8a45` | Thrace Macula | other: Thrace Macula | other: Trakien Macula |
| Planetary Features 023 | `2bdeb8943a7e5afb796f43404c6a1311` | Place in northern Greece where Cadmus stopped in his search for Europa. | other: Plats i norra Grekland där Cadmus stannade till i sitt sökande efter Europa. | other: Plats i norra Grekland där Kadmos stannade under sökandet efter Europa. |
| Planetary Features 023 | `4017117947b3c5b91242bd08e743abea` | Celtic sun god, equated with Apollo in that character; found mainly in Aquileia (now at NE Italy). | other: Keltisk solgud, likställd med Apollo i den karaktären; hittades främst i Aquileia (nu i NE Italien). | other: Keltisk solgud som jämställdes med Apollon i den egenskapen; belagd främst i Aquileia (i dagens nordöstra Italien). |
| Planetary Features 023 | `67ce4ac0b13bf9eff5ad70e594975ca8` | Romano-Celtic (Gallic) god of healing identified with several therapeutic springs and mineral baths. | other: Romansk-keltisk (gallisk) helandegud som identifierats med flera terapeutiska källor och mineralbad. | other: Romersk-keltisk (gallisk) läkegud som förknippas med flera hälsokällor och mineralbad. |
| Planetary Features 023 | `399808cf66021dc18f49e3b022821428` | Romano-Celtic (Continental Europe) god of healing associated with medicinal hot springs and hot mineral waters. | other: Romansk-keltisk (Kontinentaleuropa) läkegud som förknippas med medicinska varma källor och heta mineralvatten. | other: Romersk-keltisk läkegud från kontinentala Europa, förknippad med varma källor och varmt mineralvatten med läkande egenskaper. |
| Planetary Features 023 | `58fb1ca4ed2a5d916fa4dbf9710dd349` | In Celtic mythology, one of the islands of Earthly paradise seen during Bran's voyage. | other: I keltisk mytologi en av öarna i det jordiska paradiset som sågs under Brans resa. | other: I keltisk mytologi en av öarna i jordparadiset som Bran såg under sin resa. |
| Planetary Features 023 | `55398bb2baa57de7f4da34474d521a09` | In Celtic mythology, island where Midir had a stronghold. | other: I den keltiska mytologin en ö där Midir hade ett fäste. | other: I keltisk mytologi en ö där Midir hade sitt fäste. |
| Planetary Features 023 | `4fac6d2a1e8b4255f13ed966b22fb5cc` | Powys Regio | other: Powys region | other: Powys Regio |
| Planetary Features 023 | `83b99c2778da597721a9ed7a4751dd01` | In Celtic mythology, ancient kingdom of mid-Wales. | other: I keltisk mytologi, forntida kungarike i mellersta Wales. | other: I keltisk mytologi ett forntida rike i mellersta Wales. |
| Planetary Features 023 | `34a21b22a49cb2faa7954207fca73a0a` | In Celtic mythology, the main royal residence of the High Kings. | other: I den keltiska mytologin, det viktigaste kungliga residenset för de höga kungarna. | other: I keltisk mytologi högkungarnas främsta kungliga residens. |
| Planetary Features 023 | `64671919fba44d2774088fb2d313add1` | Moytura Regio | other: Moytura Region | other: Moytura Regio |
| Planetary Features 023 | `e352580fbd7ebf107bc1e9831814159a` | Location of battles between the Fomorians and the Tautha de Danann. | other: Plats för strider mellan Fomorians och Tautha de Danann. | other: Plats för striderna mellan fomorerna och Tuatha Dé Danann. |
| Planetary Features 023 | `e5a7ab6a1f3b7ad4a8cbe7916f945b19` | In Celtic mythology, pass to which the Tuatha Dé Dannan retreated before the battle with the Fir Bolgs. | other: I keltisk mytologi, pass dit Tuatha Dé Dannan drog sig tillbaka före striden mot Fir Bolgs. | other: I keltisk mytologi passet dit Tuatha Dé Danann drog sig tillbaka före striden mot Fir Bolg-folket. |
| Planetary Features 023 | `f259ac5ab541576ce54d5859be78fa1c` | Dyfed Regio | other: Dyfed-regionen | other: Dyfed Regio |
| Planetary Features 023 | `edebf9964614a34f4c9707da1067ba82` | In Welsh mythology, the southwestern kingdom of Wales just east of Annwn, containing a mysterious realm. | other: I walesisk mytologi, det sydvästra kungariket i Wales strax öster om Annwn, som innehåller ett mystiskt rike. | other: I walesisk mytologi ett sydvästligt rike i Wales, strax öster om Annwn, med ett mystiskt land. |
| Planetary Features 023 | `9876e5610ee68d24c081695406643b47` | Traditional name of the Welsh Otherworld where sparkling wine is the normal beverage, and age and sickness are unknown. | other: Traditionellt namn på den walesiska andra världen där mousserande vin är den normala drycken, och ålder och sjukdom är okända. | other: Traditionellt namn på walesarnas andra värld, där mousserande vin är den vanliga drycken och ålder och sjukdom är okända. |
| Planetary Features 023 | `b383889d7d5e9551d0ea392be6fe6027` | Theban king of gods. | other: Thebans kung av gudar. | other: Gudarnas kung i Thebe. |
| Planetary Features 023 | `f8d0d5373ad8ffcfdc8f91292a35628e` | Akkadian god from whom the hero Atra-hasis was created. | other: Akkadisk gud från vilken hjälten Atra-hasis skapades. | other: Akkadisk gud som hjälten Atra-hasis skapades ur. |
| Planetary Features 023 | `cf926e2b57a8d92cd6e7db416e48be6f` | Assyro-babylonian god of water, wisdom, and the earth. | other: Assyro-babylonisk gud för vatten, visdom och jord. | other: Assyro-babylonisk gud för vatten, visdom och jorden. |
| Planetary Features 023 | `2f1316661cc206f6dfe4cf9d8476a78b` | Phoenician; divinity of Tyre. | other: Fenicier; gudomlighet från Tyros. | other: Fenicisk gudomlighet från Tyros. |
| Planetary Features 023 | `ec623d0ecb716441350555c301e93c4e` | Tutelary goddess who guarded intestines of the dead. | other: Tutelärgudinna som vaktade de dödas tarmar. | other: Skyddsgudinna som vaktade de dödas inälvor. |
| Planetary Features 024 | `c9b24c0931b31ecf761fd079f93062b3` | Assyro-Babylonian; sought immortality after Enkidu died. | other: Assyro-babylonier; sökte odödlighet efter Enkidus död. | other: Assyrisk-babylonisk; sökte odödlighet efter Enkidus död. |
| Planetary Features 024 | `14ab9f988395fa66d5d84e66ee398e95` | Sumerian god of summer heat. | other: Sumerisk gud för sommarvärme. | other: Sumerisk gud för sommarhetta. |
| Planetary Features 024 | `ac3ec8e29d50cdc14064baa0358c2e8a` | Sumerian goddess of underworld, seen by Enkidu in a dream. | other: Underjordens gudinna, sumerisk, som Enkidu såg i en dröm. | other: Sumerisk underjordsgudinna som Enkidu såg i en dröm. |
| Planetary Features 024 | `b24827482ff8e77377a5c1775b28e674` | Assyro-Babylonian; terrestrial progenitor goddess. | other: Assyro-babylonisk; gudinna för jordiska stamfäder. | other: Assyrisk-babylonisk stammodergudinna för de jordiska gudarna. |
| Planetary Features 024 | `70f6791f556f098b87a2f754a6843bee` | Sumerian goddess of brewing. | other: Sumerisk gudinna för bryggning. | other: Sumerisk gudinna för ölbryggning. |
| Planetary Features 024 | `e853ae059ae55e96bee35eb4a392c2db` | Assyro-Babylonian god of justice. | other: Assyro-babylonisk gud för rättvisa. | other: Assyrisk-babylonisk rättvisans gud. |
| Planetary Features 024 | `f6fa521a25cd1fdd68aadd4f3925a53f` | Original divine son of the Memphis triad, son of Ptah. | other: Ursprunglig gudomlig son till Memphis-triaden, son till Ptah. | other: Memfis-triadens ursprungliga gudason, född av Ptah. |
| Planetary Features 024 | `eaaed3f5435cf55ada3c9991f482da73` | Assyro-Babylonian plague demon. | other: Assyro-babylonisk pestdemon. | other: Assyrisk-babylonisk pestdemon. |
| Planetary Features 024 | `cbcb1cb1d92174f5739adb529d8c905a` | Consort to Ea, Babylonian god of water. | other: Gemål till Ea, babylonisk gud för vatten. | other: Gemål till Ea, den babyloniske vattenguden. |
| Planetary Features 024 | `657018b6cf1d73dbd058c9749f922605` | Egyptian god of the sense of sight. | other: Egyptisk gud för synsinnet. | other: Egyptisk gud för synen. |
| Planetary Features 024 | `8149ce9717a8ae621827262db07ebabc` | Egyptian; first god of Busirus. | other: Egyptier; Busirus första gud. | other: Egyptisk gud, Busirus första gud. |
| Planetary Features 024 | `c4ca5f55b610ed9fa5740c42833d4b79` | Assyro-Babylonian god of thunder. | other: Assyro-babylonisk åskgud. | other: Assyrisk-babylonisk åskgud. |
| Planetary Features 024 | `88bdd19017d20da3ca9714904aa871a0` | Sumerian-Akkadian god of power, of heavens. | other: Sumerisk-akkadisk gud för makt, för himlar. | other: Sumerisk-akkadisk gud för makt och himlen. |
| Planetary Features 024 | `b0017db0fe48b48fb804da985797e78a` | Babylonian moon god. | other: Babylonisk månggud. | other: Babylonisk mångud. |
| Planetary Features 024 | `855be548944eaab76393126da6f2b6e7` | Assyro-Babylonian; nature god of the air, hurricanes, and nature. | other: Assyro-babylonier; naturgud för luften, orkaner och naturen. | other: Assyrisk-babylonisk natur- och luftgud, förknippad med orkaner. |
| Planetary Features 024 | `2af27ff3d88e3f65c9b68552dfe6b86e` | Egyptian lion-headed goddess; Anhur's wife. | other: Egyptisk gudinna med lejonhuvud; Anhurs hustru. | other: Egyptisk gudinna med lejonhuvud, Anhurs hustru. |
| Planetary Features 025 | `168d5f88e0080a24aeff62ff3d6ecf3f` | Egyptian god of the Nile. | other: Egyptisk gud för Nilen. | other: Nilens egyptiska gud. |
| Planetary Features 025 | `7b6c317f1d085bc2f8639bdd37d67f08` | Spirit of the harvest, one of the sons of El. | other: Skördens ande, en av El:s söner. | other: Skördens gud, en av Els söner. |
| Planetary Features 025 | `737d7fd94cca583a52497900d9a29e40` | Sumerian male deity; upper parts are human, lower parts a serpent. | other: Sumerisk manlig gudom; övre delen är en människa, nedre delen en orm. | other: Sumerisk manlig gudom med människokropp upptill och ormkropp nedtill. |
| Planetary Features 025 | `64d148189cb312c37f46a3ede349a918` | Assyro-Babylonian; asked the eagle for an herb to give him an heir. | other: Assyro-babylonier; bad örnen om en ört som skulle ge honom en arvinge. | other: Assyrisk-babylonisk; bad örnen om en ört som skulle ge honom en arvinge. |
| Planetary Features 025 | `cc66e61fcade22d734d5a1ea889974c4` | ”Horus of the Two Horizons”, form of Egyptian god Horus who represents the path of the sun. | other: ”Horus av de två horisonterna”, en form av den egyptiske guden Horus som representerar solens bana. | other: ”Horus över de två horisonterna”, en form av den egyptiske guden Horus som representerar solens bana. |
| Planetary Features 025 | `44928e9c467a83fd217671c83ebcef0f` | Assyro-babylonian king of the underworld. | other: Assyro-babylonisk kung av underjorden. | other: Assyrisk-babylonisk kung över underjorden. |
| Planetary Features 025 | `74a3378955c0710b77a7d3da9bd3943d` | Egyptian childbirth goddess. | other: Egyptisk gudinna för barnafödande. | other: Egyptisk förlossningsgudinna. |
| Planetary Features 025 | `f4ada05121d8045546757103fb9dca4d` | Elamite god of the tempest. | other: Elamitisk gud för stormen. | other: Elamitisk stormgud. |
| Planetary Features 025 | `1ddc10f338ff5bc7c34776ef31b008bb` | Assyro-Babylonian goddess of dew. | other: Assyro-babylonisk gudinna för dagg. | other: Assyrisk-babylonisk dagg-gudinna. |
| Planetary Features 025 | `0bddffee84777d200e37375f374ba1d4` | Assyro-Babylonian; lost immortality when, at Ea's advice, he refused food of life. | other: Assyro-babylonier; förlorade odödligheten när han på Eas inrådan vägrade ta emot livets mat. | other: Assyrisk-babylonisk; förlorade odödligheten när han på Eas inrådan avböjde livets föda. |
| Planetary Features 025 | `e38b28d6edeb312ab63bc431d39ba4f7` | Hunter god in Tyre. | other: Jägargud i Tyrus. | other: Jägargud i Tyros. |
| Planetary Features 025 | `79b73cc42bb182e584364a316f9c68fc` | Son of Ba'al, spirit of springs. | other: Son till Ba'al, fjädrarnas ande. | other: Son till Ba'al, källornas gud. |
| Planetary Features 025 | `fb63390cd2bc2748e1e65b897c1b8cde` | Egyptian gigantic serpent symbolizing chaos or nonexistence. | other: Egyptisk gigantisk orm som symboliserar kaos eller icke-existens. | other: Egyptisk jättelik orm som symboliserar kaos eller icke-existens. |
| Planetary Features 025 | `12ddbce517db1f8485029a24afa3ea6d` | Exceedingly wise' hero of Akkadian myth, survived the great flood. | other: En mycket klok hjälte i den akkadiska myten som överlevde den stora översvämningen. | other: Mycket vis hjälte i akkadisk mytologi som överlevde den stora översvämningen. |
| Planetary Features 025 | `cc75e2d8cbdbb15a533b3657298098ed` | Phoenician god; inventor of bait, fishing hooks and line, first to sail. | other: Fenicisk gud; uppfinnare av bete, fiskekrokar och fiskelinor, först med att segla. | other: Fenicisk gud, uppfinnare av agn, fiskekrokar och fiskelina samt den förste att segla. |
| Planetary Features 025 | `c59e4b9f718d6b49dc8381612331f3e2` | Iranian healing god. | other: Iransk helande gud. | other: Iransk läkegud. |
| Planetary Features 025 | `3ea425e0dbb807dd1444878a21d2d962` | Babylonian sky and health deity, queen of the gods, and mother of Marduk in some accounts. | other: Babylonisk himmel- och hälsogudinna, gudarnas drottning och enligt vissa berättelser mor till Marduk. | other: Babylonisk himla- och hälsogudinna, gudarnas drottning och i vissa berättelser mor till Marduk. |
| Planetary Features 025 | `ffe56c53310393c567677e4658cd9480` | Tyre; greatest god of Gebal; farmer god. | other: Tyros; Gebals största gud; bondegud. | other: Tyros; Gebals främsta gud och jordbruksgud. |
| Planetary Features 025 | `9dd2e47babb4df7ab2cfb1b545c2901a` | Assyro-Babylonian warrior god. | other: Assyro-babylonisk krigargud. | other: Assyrisk-babylonisk krigsgud. |
| Planetary Features 025 | `ef96ed3d7207861563c7801fbb5e2bc1` | Phoenician; Canaanite god. | other: Fenicisk; kanaanitisk gud. | other: Fenicisk-kanaaneisk gud. |
| Planetary Features 025 | `874d620d52320fbca0713629bcafd0eb` | Goddess who breathed into men the breath of life; daughter of Anu and patroness of Lagash. | other: Gudinna som gav människorna livets andedräkt; dotter till Anu och beskyddarinna av Lagash. | other: Gudinna som blåste livets andedräkt in i människor; dotter till Anu och beskyddarinna för Lagash. |
| Planetary Features 026 | `3579a6b6e18c718b9b48daed7bb89581` | Egyptian sky god whose eyes are the sun and the moon, a form of Horus. | other: Egyptisk himmelsgud vars ögon är solen och månen, en form av Horus. | other: Egyptisk himmelsgud vars ögon är solen och månen; en form av Horus. |
| Planetary Features 026 | `76a7157538efffa9423c3a8f6690b7cd` | Phoenician; god of the west. | other: Fenicier; västerlandets gud. | other: Fenicisk gud för västerlandet. |
| Planetary Features 026 | `2dbbb643b30ec661ad0fb5e3d5787555` | Gigantic lion-headed bird-like figure, the Sumerian Thunderbird. | other: Gigantisk fågelliknande figur med lejonhuvud, den sumeriska åskfågeln. | other: Väldig fågelliknande gestalt med lejonhuvud, den sumeriska åskfågeln. |
| Planetary Features 026 | `d0f8a9844dd33189c9de8b4b7ed2b638` | Egyptian god of marriage. | other: Egyptisk gud för äktenskap. | other: Egyptisk äktenskapsgud. |
| Planetary Features 026 | `91071f34e4c2af0ac2cf198e243389ab` | Phoenician; mythical hero versed in art of divination. | other: Fenicier; mytisk hjälte som var kunnig i spådomskonst. | other: Fenicisk hjälte som behärskade spådomskonsten. |
| Planetary Features 026 | `6db67729bb93067af7951063d6c43966` | Town where Hathor was chief goddess. (Name changed from Dendera Facula.) | other: Stad där Hathor var huvudgudinna. (Namnet har ändrats från Dendera Facula.) | other: Stad där Hathor var huvudgudinna. (Namnet ändrades från Dendera Facula.) |
| Planetary Features 026 | `f2240998a4b57a1ef699ba3b6fa32a89` | Egyptian goddess of the dwelling place of the dead. | other: Egyptisk gudinna för de dödas boning. | other: Egyptisk gudinna över de dödas boning. |
| Planetary Features 026 | `ee5e9ce27a31862bf2e9aaca62f66785` | Phoenician; divinity of Sidon. | other: Fenicier; gudomlighet från Sidon. | other: Fenicisk gudomlighet från Sidon. |
| Planetary Features 026 | `a5b58ab4cce6d38ad9cef6637b56ca52` | Sumerian god of rain. | other: Sumerisk gud för regn. | other: Sumerisk regngud. |
| Planetary Features 026 | `0c66d82f569b0dad010d89e51e3b9c0d` | Nega god, spirit of forest vegetation. | other: Nega gud, ande av skogsvegetation. | other: Fenicisk gud från Nega, skogsvegetationens ande. |
| Planetary Features 026 | `f5ceb329a6c2cde9a60da33b3228a77a` | Possible father of Ganymede. | other: Möjligen far till Ganymede. | other: Möjligen far till Ganymedes. |
| Planetary Features 026 | `a91b21b8d0ea0e170d17944e038c60ce` | Babylonian terrifying guardian of the cedar forests. | other: Babylonisk skräckinjagande väktare av cederskogarna. | other: Skräckinjagande babylonisk väktare av cederskogarna. |
| Planetary Features 026 | `ce30e833719ec980e8e996175f18c650` | Tyre; god of brick making. | other: Tyre; gud för tegelstenstillverkning. | other: Tyros; gud för tegeltillverkning. |
| Planetary Features 026 | `413abbad48db6ab369f8c5da5b84b695` | Heliopolis Earth god. | other: Heliopolis Jordgud. | other: Jordgud från Heliopolis. |
| Planetary Features 026 | `2b0717e308ae742d5de05ec798930c2c` | Assyro-Babylonian; health god. | other: Assyro-babylonisk; hälsogud. | other: Assyrisk-babylonisk hälsogud. |
| Planetary Features 026 | `08693083f2f99360e324b8b50e50a83e` | Egyptian goddess; wife of Osiris. | other: Egyptisk gudinna; hustru till Osiris. | other: Egyptisk gudinna, hustru till Osiris. |
| Planetary Features 026 | `6895ba28dfa831cc408202c37dff4659` | Babylonian goddess of discord and hostility. | other: Babylonisk gudinna för oenighet och fientlighet. | other: Babylonisk gudinna för osämja och fiendskap. |
| Planetary Features 027 | `d565092a8c96d762fa1e1fd815884d03` | God of transformations for the Heliopitans. | other: Förvandlingens Gud för Heliopitans. | other: Förvandlingarnas gud för invånarna i Heliopolis. |
| Planetary Features 027 | `0b7aab362df80ad011517fcbec02e87a` | Assyro-Babylonian; conquered leader of Tiamat's forces whose blood was used to create man. | other: Assyro-babylonier; erövrad ledare för Tiamats styrkor vars blod användes för att skapa människan. | other: Assyrisk-babylonisk gud; besegrad ledare för Tiamats styrkor, vars blod användes för att skapa människan. |
| Planetary Features 027 | `21123f72ea29c9935d54d68ddd1dec75` | Sumerian god of the underworld. | other: Sumerisk gud av underjorden. | other: Sumerisk gud i underjorden. |
| Planetary Features 027 | `409cb7039f99f9beaf364b4e3eab3c13` | Phoenician; spirit of the harvest. | other: Fenicisk; skördens ande. | other: Fenicisk ande för skörden. |
| Planetary Features 027 | `11698d433fc549abdf2b7e33a339d005` | Sumerian god of intellectual activity. | other: Sumerisk gud för intellektuell aktivitet. | other: Sumerisk gud för intellektuell verksamhet. |
| Planetary Features 027 | `97a1043d4c8578d6ae70c2f6bccf90cd` | Egyptian lion and war goddess. | other: Egyptiskt lejon och krigsgudinna. | other: Egyptisk lejon- och krigsgudinna. |
| Planetary Features 027 | `0cdbc2f04619b758c7fcffabb45e6fd8` | Title of Enki as patron of singers; also Babylonian priest. | other: Titel på Enki som beskyddare av sångare; även babylonisk präst. | other: Titel på Enki som sångarnas beskyddare; även babylonisk präst. |
| Planetary Features 027 | `916f366bfadc8087fb805a6db1393321` | West Semitic god of wind. | other: Västsemitisk gud för vind. | other: Västsemitisk gud för vinden. |
| Planetary Features 027 | `cc880ffb3cd52edc7931bf376dfbd169` | Egyptian warrior goddess; goddess of domestic arts. | other: Egyptisk krigargudinna; gudinna för hushållskonst. | other: Egyptisk krigsgudinna och gudinna för hushållskonster. |
| Planetary Features 027 | `0cb15295b8e4834b92a5bbcef2137c88` | Nut | other: Mutter | other: Nut |
| Planetary Features 027 | `66c2720ea474114ceba21ec521b15892` | Egyptian town where Sebek's triad worshiped; present Kom Ombo. | other: Egyptisk stad där Sebeks triad dyrkade; nuvarande Kom Ombo. | other: Egyptisk stad där Sebeks triad dyrkades; nuvarande Kom Ombo. |
| Planetary Features 027 | `af3f8078043c04b27aa10075d9f9aa9e` | Sovereign god of Memphis; patron of artisans. | other: Memphis suveräna gud; beskyddare av hantverkare. | other: Memphis härskargud; hantverkarnas beskyddare. |
| Planetary Features 027 | `c65df83257ecbb96fa6ab7e4dc16303f` | Minor Babylonian goddess of wisdom; Gilgamesh's mother. | other: Mindre babylonisk visdomsgudinna; Gilgameshs mor. | other: Mindre babylonisk visdomsgudinna; mor till Gilgamesh. |
| Planetary Features 028 | `a5d2265e961b4274ccd1176fd883b322` | Assyrian supreme deity. | other: Assyrisk högsta gudom. | other: Assyriens högsta gudom. |
| Planetary Features 028 | `260105134ad504ebca7e4fbd74dd97c4` | Akkadian youthful god of vegetation; Ishtar's son. | other: Akkadisk ungdomlig gud för växtlighet; Ishtars son. | other: Akkadisk ung gud för växtligheten; son till Ishtar. |
| Planetary Features 028 | `bc9eba04c8c01f4b041776ced350d77d` | Assyro-Babylonian goddess who invented writing with her husband Nabu. | other: Assyro-babylonisk gudinna som uppfann skriften tillsammans med sin make Nabu. | other: Assyrisk-babylonisk gudinna som tillsammans med maken Nabu uppfann skriften. |
| Planetary Features 028 | `7a9ca7ed62c992170c1de2cc4e92d695` | Greek; father of Ganymede. | other: Grek; far till Ganymedes. | other: Grekisk mytologi: far till Ganymedes. |
| Planetary Features 028 | `8489e78c3cdf972ac259bcf670514f25` | Phoenician; Byblos god. | other: Fenicisk; Byblos gud. | other: Fenicisk gud från Byblos. |
| Planetary Features 028 | `5bc5479fec288ded667061f508f5ca15` | Wife of Khnum, Egyptian god of the Cataracts. | other: Hustru till Khnum, egyptisk gud för katarakterna. | other: Khnums hustru; egyptisk gudinna för Nilens katarakter. |
| Planetary Features 028 | `5a7f06a075ac922d95e0da146a925e16` | Assyro-Babylonian; torch of the gods. | other: Assyro-babylonisk; gudarnas fackla. | other: Assyrisk-babylonisk gudinna, gudarnas fackla. |
| Planetary Features 028 | `05a50723dd7c422c087c5cb1cde4e128` | Egyptian healing god. | other: Egyptisk helande gud. | other: Egyptisk gud som stod för läkedom. |
| Planetary Features 028 | `fe4ac037643917ef43624165beb00ad1` | Egyptian god of air. | other: Egyptisk gud för luft. | other: Egyptisk gud för luften. |
| Planetary Features 028 | `3fd9a6808f120c10be0d12a435f3e6e1` | Sin | other: Synd | other: Sin |
| Planetary Features 028 | `61725bbb0244fea5880bff579d603a6f` | Egyptian moon god; invented all arts and sciences. | other: Egyptisk mångud; uppfann alla konstarter och vetenskaper. | other: Egyptisk mångud som uppfann alla konstarter och vetenskaper. |
| Planetary Features 028 | `b50d5a289138d25cf8dae29e01059345` | Jackal-headed warrior god, god of the dead. | other: Schakalhuvad krigargud, de dödas gud. | other: Krigsgud med huvud som en schakal; även de dödas gud. |
| Planetary Features 028 | `2a973cd7cc3742f5e79cdaeca8c35e80` | Assyro-Babylonian; Carthaginian goddess. | other: Assyro-babylonisk; karthagisk gudinna. | other: Assyrisk-babylonisk gudinna från Karthago. |
| Planetary Features 028 | `0e4f4d5ee7b7476c37e56b33e95f21a9` | Ancient Egyptian jackal deity. | other: Forntida egyptisk schakalgud. | other: Fornegyptisk gud med huvud som en schakal. |
| Planetary Features 028 | `5f62f2b98cd0a2fdff536ee817b3a37a` | In Greek mythology, legendary king of Troy, nephew (or possibly father) of Ganymede. | other: I den grekiska mytologin, legendarisk kung av Troja, brorson (eller möjligen far) till Ganymedes. | other: I grekisk mytologi: sagokung av Troja, Ganymedes brorson (eller möjligen far). |
| Planetary Features 028 | `5c553204514e1f9c7727c0e9e9ea7f12` | Principal water god of the Apsu. | other: Apsu-folkets främsta vattengud. | other: Den främsta guden för Apsus vatten. |
| Planetary Features 028 | `dff3e3e9a9a0ec537efa6698382e1af3` | Phoenician moon god who battled with Keret in Negeb. | other: Fenicisk mångud som kämpade mot Keret i Negeb. | other: Fenicisk mångud som kämpade mot Keret i Negev. |
| Planetary Features 028 | `437a349faefb136b8bd49d92d68c8d92` | Swamp where Isis hid Osiris' body. | other: Träsk där Isis gömde Osiris kropp. | other: Träsket där Isis gömde Osiris kropp. |
| Planetary Features 028 | `1f7dd17375f5f4d6f3739fb0adf1c641` | Town in lower Egypt where Osiris was first installed as local god. | other: Stad i nedre Egypten där Osiris först installerades som lokal gud. | other: Stad i Nedre Egypten där Osiris först dyrkades som lokal gud. |
| Planetary Features 028 | `6fb24a3e82d2b39b866d3298fa203514` | Ancient capitol of lower kingdom. | other: Forntida huvudstad i nedre riket. | other: Forntida huvudstad i Nedre Egypten. |
| Planetary Features 029 | `241a57814dcddad90c4c5fa4d6d8bcf2` | Ancient capitol of upper kingdom. | other: Forntida huvudstad i övre kungadömet. | other: Forntida huvudstad i Övre Egypten. |
| Planetary Features 029 | `f514b40a0787dbf230a8f5b4fcb53171` | Early town from which caravans departed. | other: Tidig stad från vilken karavaner avgick. | other: Forntida stad varifrån karavaner utgick. |
| Planetary Features 029 | `91c96359de99931a6a980ad344a72aec` | Sacred Egyptian city of the sun. | other: Helig egyptisk solstad. | other: Helig egyptisk stad där solen dyrkades. |
| Planetary Features 029 | `a43797517cc47bb79e64ad00394be0bf` | Oasis oracle of Zeus-Ammon; visited by Alexander. | other: Oasis Zeus-Ammons orakel; besökt av Alexander. | other: Oas med oraklet för Zeus-Ammon; Alexander besökte den. |
| Planetary Features 029 | `7d6ab20061b45d9b9649a60933b8d612` | Island where Hapi, Egyptian Nile god, resided. | other: Ö där Hapi, den egyptiske Nilguden, bodde. | other: Ö där Hapi, egyptiernas gud för Nilen, bodde. |
| Planetary Features 029 | `2965390465dcd493c0d8a86d85c6eba3` | Dragon monster, or divine natural force produced by Apsu and Tiamat. | other: Drakmonster eller gudomlig naturkraft som skapades av Apsu och Tiamat. | other: Monster i drakgestalt eller gudomlig naturkraft som Apsu och Tiamat frambringade. |
| Planetary Features 029 | `e3b6d58c0e69c281c0bf0c3124a049e6` | Dragon of chaos slain by Marduk. | other: Kaosets drake som dödades av Marduk. | other: Kaosdrake som Marduk dräpte. |
| Planetary Features 029 | `6f55dcdc34dd74cb00e0a0586256b3ea` | Wadi in Jordan, associated with red sandstone cliffs and ancient copper mines. | other: Wadi i Jordanien, förknippad med röda sandstensklippor och gamla koppargruvor. | other: Wadi i Jordanien, förknippad med röda sandstensklippor och forntida koppargruvor. |
| Planetary Features 029 | `71c4e889ef564de4f408d279c0d6eaa6` | Wadi in Jordan, proximal to Petra archeological site. | other: Wadi i Jordanien, i närheten av den arkeologiska platsen Petra. | other: Wadi i Jordanien, nära den arkeologiska platsen Petra. |
| Planetary Features 029 | `bc1d6bf35bc4571ca758184aa2eaecde` | Rum Patera | other: Rom Patera | other: Rum Patera |
| Planetary Features 029 | `1c086413adedffffce068cc1a6d07937` | Wadi in Jordan associated with travels of T. E. Lawrence, petroglyphs, and several Neolithic sites. | other: Wadi i Jordanien som förknippas med T.E. Lawrences resor, petroglyfer och flera neolitiska platser. | other: Wadi i Jordanien, förknippad med T. E. Lawrences resor, hällristningar och flera fornlämningar från yngre stenåldern. |
| Planetary Features 029 | `f674b5348aa174f2e57fd20f0240c3c4` | Wadi in Egypt, associated with petroglyphs and ancient mining. | other: Wadi i Egypten, förknippad med petroglyfer och forntida gruvdrift. | other: Wadi i Egypten, förknippad med hällristningar och forntida gruvdrift. |
| Planetary Features 029 | `b8d92bad2c8da8403384ba4440699665` | Wadi in Egypt, site of ancient monasteries, proximal to site of Antoine de Saint-Exupéry’s aircraft crash that inspired the novella “The Little Prince”. | other: Wadi i Egypten, plats för gamla kloster, nära platsen för Antoine de Saint-Exupérys flygolycka som inspirerade till novellen "Den lille prinsen". | other: Wadi i Egypten med forntida kloster, nära platsen där Antoine de Saint-Exupérys flygplan kraschade och inspirerade honom till kortromanen ”Lille prinsen”. |
| Planetary Features 029 | `f5b124bf0713bf3935c2685005945326` | Wadi in Lebanon, Neolithic archaeological site. | other: Wadi i Libanon, neolitisk arkeologisk utgrävningsplats. | other: Wadi i Libanon med en arkeologisk plats från yngre stenåldern. |
| Planetary Features 029 | `cd83460565698768f8afa099c5f4ac9f` | Philibert Jacques; British astronomer (1880-1961). | other: Philibert Jacques; brittisk astronom (1880–1961). | other: Philibert Jacques Melotte, brittisk astronom (1880–1961). |
| Planetary Features 029 | `e35c1ac598b02cc8bb6959cf636400ca` | Edward E.; American astronomer (1857-1923). | other: Edward E.; amerikansk astronom (1857–1923). | other: Edward Emerson Barnard, amerikansk astronom (1857–1923). |
| Planetary Features 029 | `ef777975b78a1aef73b3c875f289ba83` | Simon; German astronomer (1570-1624). | other: Simon; tysk astronom (1570–1624). | other: Simon Marius, tysk astronom (1570–1624). |
| Planetary Features 029 | `28bd3eb0afcea020d19d25f0ecb071eb` | Seth Barnes; American astronomer (1891-1963). | other: Seth Barnes; amerikansk astronom (1891–1963). | other: Seth Barnes Nicholson, amerikansk astronom (1891–1963). |
| Planetary Features 029 | `9c799a5a8b2f9303e4e4db7eb13aae99` | Charles D.; American astronomer (1867-1951). | other: Charles D.; amerikansk astronom (1867–1951). | other: Charles Dillon Perrine, amerikansk astronom (1867–1951). |
| Planetary Features 029 | `bb93e967724d87c776296a7c8e4cc0f3` | Assyro-Babylonian town in the land known as Akkad. | other: Assyro-babylonisk stad i det land som kallas Akkad. | other: Assyrisk-babylonisk stad i landet Akkad. |
| Planetary Features 029 | `dd40c7ae296cdbbba3cd4717a6eb7289` | Town in Egypt where Bast was worshipped. | other: Stad i Egypten där Bast dyrkades. | other: Stad i Egypten där gudinnan Bast dyrkades. |
| Planetary Features 030 | `5642b007f4cf16692eb20b0016ebd618` | Ancient Sumerian seat of moon worship. | other: Forntida sumerisk plats för måndyrkan. | other: Forntida sumeriskt centrum för måndyrkan. |
| Planetary Features 030 | `9cd6f1982a85f823c00c24e8f330d3d6` | Egyptian; chaos; primordial ocean; held germ of all things. | other: Egyptisk; kaos; urhav; innehöll fröet till allting. | other: Egyptisk gudomlighet för kaos och urhavet; bar fröet till allt. |
| Planetary Features 030 | `13102fedced5386499df5867f193ece8` | Aquarius Sulcus | other: Vattumannen Sulcus | other: Aquarius Sulcus |
| Planetary Features 030 | `d1cccabe1b072e74728896336040ab34` | Greek; Zeus set Ganymede among the stars as the constellation of Aquarius, the water carrier. | other: Grekiska; Zeus placerade Ganymedes bland stjärnorna som konstellationen Vattumannen, vattenbäraren. | other: Grekisk mytologi: Zeus satte Ganymedes på stjärnhimlen som Vattumannen, vattenbäraren. |
| Planetary Features 030 | `ed83b7a022e2351448a05233c7251550` | Sumerian holy cosmic chamber of the gods. | other: Sumerisk helig kosmisk kammare för gudarna. | other: Sumerisk helig kammare i gudarnas kosmiska värld. |
| Planetary Features 030 | `1d3b2c04fb4d2a66627c42f88b5c800b` | Ancient Babylonian town. | other: Gammal babylonisk stad. | other: Forntida babylonisk stad. |
| Planetary Features 030 | `fcb7289bdb838acc02cac0d50e3e429c` | Greek; where Ganymede was abducted by Zeus disguised as an eagle. | other: Grekisk; där Ganymedes bortfördes av Zeus förklädd till örn. | other: Grekisk mytologi: platsen där Zeus rövade bort Ganymedes förklädd till örn. |
| Planetary Features 030 | `09166cf45f345199c2be7228c95b00da` | Assyro-Babylonian town on the banks of the Euphrates River where the gods planned the great flood. | other: Assyro-babylonisk stad vid floden Eufrats strand där gudarna planerade den stora översvämningen. | other: Assyrisk-babylonisk stad vid floden Eufrat, där gudarna planerade den stora översvämningen. |
| Planetary Features 030 | `5f3bd5b62a60641edaa2e60a540a9029` | Greek; where Ganymede was abducted an eagle. | other: Grekiska; där Ganymedes blev bortförd av en örn. | other: Grekisk mytologi: platsen där Ganymedes rövades bort av en örn. |
| Planetary Features 030 | `ac24ffcd20f62eaf3a4c1cea16a7559f` | Greek; where Ganymede was abducted by an eagle. | other: Grekiska; där Ganymedes blev bortförd av en örn. | other: Grekisk mytologi: platsen där Ganymedes rövades bort av en örn. |
| Planetary Features 030 | `5c848c75350106b3baebe064b7ab6293` | Ancient Babylonian seat of sun worship, in present-day Iran. | other: Det forna Babyloniens säte för soldyrkan, i nuvarande Iran. | other: Forntida babyloniskt centrum för soldyrkan i nuvarande Iran. |
| Planetary Features 030 | `ef9aa10ae957d53988ea30ed70587dd3` | Sumero-Akkadian; primordial ocean. | other: Sumero-Akkadiska; urhavet. | other: Urhavet i sumerisk och akkadisk mytologi. |
| Planetary Features 030 | `9a5852fc21f2591ac94f479bc2c19d17` | Akkadian town, location of the Sumerian god Nabu's principal sanctuary. | other: Akkadisk stad, plats för den sumeriske guden Nabus främsta helgedom. | other: Akkadisk stad med den sumeriske guden Nabus främsta helgedom. |
| Planetary Features 030 | `2fbc3ad55e096d92b5dc285fdb34b982` | Assyro-Babylonian; the tumult of the waves at the place where the waters of primordial freshwater ocean Apsu and salt sea Tiamat are mingled. | other: Assyro-babyloniska; vågornas tumult på den plats där vattnet från det ursprungliga sötvattenhavet Apsu och salthavet Tiamat blandas. | other: Assyrisk-babylonisk mytologi: vågornas tumult där sötvattenhavet Apsu blandas med salthavet Tiamat. |
| Planetary Features 030 | `db97a26decfd672d96cfb6eef46b44e7` | Assyro-Babylonian; celestial-world home of Lakhmu and Lakhamu. | other: Assyro-babyloniska; hemvist i den himmelska världen för Lakhmu och Lakhamu. | other: Assyrisk-babylonisk mytologi: Lakhmus och Lakhamus hem i den himmelska världen. |
| Planetary Features 030 | `2e4022bc92d5871b0cfa3197a6b2cb9f` | Akkadian town that was built by Marduk. | other: Akkadisk stad som byggdes av Marduk. | other: Akkadisk stad som enligt myten byggdes av Marduk. |
| Planetary Features 030 | `d95d7ee8f037224870df71549894777e` | Assyro-Babylonian; mountain with twin peaks where sun rose and set. | other: Assyro-babyloniska; berg med tvillingtoppar där solen gick upp och ner. | other: Assyrisk-babylonisk mytologi: berg med tvillingtoppar där solen gick upp och ned. |
| Planetary Features 030 | `28227e2fe2cefe671c0a6ed179e6c3d1` | Early Babylonian town. | other: Tidig babylonisk stad. | other: Stad från det tidiga Babylonien. |
| Planetary Features 031 | `9094034c338f98be9e6917530353252a` | Temple that was the chief sanctuary of Isis. | other: Templet som var Isis främsta helgedom. | other: Tempel som var Isis främsta helgedom. |
| Planetary Features 031 | `85c178614a91d3f81e53fcc696ae12e3` | Greek; where Ganymede and Hebe were worshipped as rain-givers. | other: Grekiska; där Ganymedes och Hebe dyrkades som regngivare. | other: Grekisk mytologi: plats där Ganymedes och Hebe dyrkades som regngudar. |
| Planetary Features 031 | `9736ac9c1529776e40b721c035e5444b` | Greek; kingdom in Asia Minor where Ganymede was born. | other: Grekiska; kungadöme i Mindre Asien där Ganymedes föddes. | other: Grekisk mytologi: rike i Mindre Asien där Ganymedes föddes. |
| Planetary Features 031 | `125b89dcda8d438b0815c8e1f681243c` | Assyro-Babylonian; tumultuous sea from which everything was generated. | other: Assyro-babyloniska; tumultartat hav från vilket allt genererades. | other: Assyrisk-babylonisk mytologi: stormigt urhav varifrån allt uppstod. |
| Planetary Features 031 | `7e5a09124e46591cee1718cebf4a5b41` | Babylonian city ruled by Gilgamesh. | other: Babylonisk stad som styrdes av Gilgamesh. | other: Babylonisk stad som Gilgamesh härskade över. |
| Planetary Features 031 | `cfd2fe68a278aca65e56430d99a56364` | Mayan “place of fright”; destination of those who escaped violent death. | other: Mayaindianernas "skräckens plats"; destination för dem som undkom en våldsam död. | other: Mayafolkets ”skräckens plats”; destination för dem som undkom en våldsam död. |
| Planetary Features 031 | `dd67c3f4f797aefef05b3cc8cfd73886` | Spa in Crimea, Ukraine. | other: Spa på Krim i Ukraina. | other: Kurort på Krim i Ukraina. |
| Planetary Features 031 | `066e65fd1db8058697d11c45a62ce4c5` | Bath | other: Badrum | other: Bath |
| Planetary Features 031 | `3c9c82599e75bd12b121cc980bd16ec6` | Spa in England. | other: Spa i England. | other: Kurort i England. |
| Planetary Features 031 | `5aa40652b2d26c1b39e1fa76acf9d74f` | Spa in France. | other: Spa i Frankrike. | other: Kurort i Frankrike. |
| Planetary Features 031 | `9f780ba85fcf5ac17fd609f6f6bd623b` | Spa on Kyushu, Japan. | other: Spa på Kyushu, Japan. | other: Kurort på Kyushu i Japan. |
| Planetary Features 031 | `0a2d099d5f6f160fb94ba47361ad76db` | Spa in Germany. | other: Spa i Tyskland. | other: Kurort i Tyskland. |
| Planetary Features 031 | `1e4c7a5b04c88fdfd7555d837397baf0` | Spa in Austria. | other: Spa i Österrike. | other: Kurort i Österrike. |
| Planetary Features 031 | `2bb5edcb9258213fae19bc9b7e41451a` | Spa in Czech Republic. | other: Spa i Tjeckien. | other: Kurort i Tjeckien. |
| Planetary Features 031 | `56c29743385f554cff666c6d10cd0b06` | Spa in New York, USA. | other: Spa i New York, USA. | other: Kurort i delstaten New York i USA. |
| Planetary Features 031 | `b402dcdb3ba3f6b2ad93f98039ef0569` | Resort in California, USA. | other: Semesteranläggning i Kalifornien, USA. | other: Kurort i Kalifornien i USA. |
| Planetary Features 031 | `893905bb393bb3d7ab13f0d7b408c93f` | Roman fortress in Gaspra, Crimea, Ukraine. | other: Romersk fästning i Gaspra, Krim, Ukraina. | other: Romersk fästning i Gaspra på Krim i Ukraina. |
| Planetary Features 031 | `c50d434d582f9ea5e34c4805ba3672ff` | Spa in India. | other: Spa i Indien. | other: Kurort i Indien. |
| Planetary Features 031 | `6a9dba872dc72e39507191e7d223bcaa` | Spa in Argentina. | other: Spa i Argentina. | other: Kurort i Argentina. |
| Planetary Features 031 | `c35dd76eda879094b70620d0d8009c38` | Spa in Egypt. | other: Spa i Egypten. | other: Kurort i Egypten. |
| Planetary Features 031 | `f0c608c6a9ba67b32ba5a8f0b1a608a0` | Spa in Mexico. | other: Spa i Mexiko. | other: Kurort i Mexiko. |
| Planetary Features 031 | `fd2bed44d570bc61e820aff71ad7ce92` | Health resort in Poland. | other: Kurort i Polen. | other: Hälsokurort i Polen. |
| Planetary Features 031 | `08faa5f5a75522e0fec3f4641656df49` | Spa in Ireland. | other: Spa i Irland. | other: Kurort i Irland. |
| Planetary Features 032 | `9c46798d5226566b12e92afc6e224624` | Spa in Greece. | other: Spa i Grekland. | other: Kurort i Grekland. |
| Planetary Features 032 | `cdeb0e64dc9ffa5796292892a901292b` | Spa in Norway. | other: Spa i Norge. | other: Kurort i Norge. |
| Planetary Features 032 | `b86189db0ad9102c6c509779d942cb3c` | Spa in Australia. | other: Spa i Australien. | other: Kurort i Australien. |
| Planetary Features 032 | `1ec263c81dfe86dde089e01f1055775f` | Spa in Sweden. | other: Spa i Sverige. | other: Kurort i Sverige. |
| Planetary Features 032 | `444c94853858f44f665673e5bc20de0b` | Spa in New Zealand. | other: Spa i Nya Zeeland. | other: Kurort i Nya Zeeland. |
| Planetary Features 032 | `948ba58e3c18eb934ebc06d428b25a94` | Spa in China. | other: Spa i Kina. | other: Kurort i Kina. |
| Planetary Features 032 | `81a0f7be4185f8870f33f5efd4b844cf` | Spa in Israel. | other: Spa i Israel. | other: Kurort i Israel. |
| Planetary Features 032 | `5749711e034da3fa58e8c7560d4b3c38` | James; Galileo Project planner. | other: James; Galileo Projektplanerare. | other: James; planerare för Galileo-projektet. |
| Planetary Features 032 | `f61af3e7c7910f34be99b89952e4a608` | Neujmin Regio | other: Neujmin-regionen | other: Neujmin Regio |
| Planetary Features 032 | `087f1a98dd70aba1329446b02709ff5d` | Grigorij N.; Russian astronomer; discoverer of Gaspra (1885-1946). | other: Grigorij N.; rysk astronom; upptäckare av Gaspra (1885–1946). | other: Grigorij Nikolajevitj Neujmin, rysk astronom som upptäckte Gaspra (1885–1946). |
| Planetary Features 032 | `7a41eea8c219d4903da35a1fa9ad1bb5` | Clayne; Galileo Project manager. | other: Clayne; Galileo Projektledare. | other: Clayne; projektledare för Galileo-projektet. |
| Planetary Features 032 | `e3191a92f01aad7cae0488be8e968cb4` | The Moon; maker of girl babies. | other: Månen; skapare av flickbebisar. | other: Månen; skapare av flickebarn. |
| Planetary Features 032 | `31051d7df0b9ceb12c17ffc33fe10385` | East Slavic god of the sun, fertility and love. | other: Östslavisk gud för solen, fruktbarhet och kärlek. | other: Östslavisk gud för solen, fruktbarheten och kärleken. |
| Planetary Features 032 | `d89f3e93b4b2db67f678f6b485899719` | Bororo folk hero; the sun. | other: Bororos folkhjälte; solen. | other: Bororo-folkets hjälte; solen. |
| Planetary Features 032 | `60020cd577bfab07e497f4c20dd02e80` | Bond-Lassell Dorsum | other: Bond-Lassell dorsum | other: Bond-Lassell Dorsum |
| Planetary Features 032 | `e96c511fa9378924dbeea8503ec60902` | G.P. Bond (American) and William Lassell (British); discovered Hyperion on the same night in 1848. | other: G.P. Bond (amerikan) och William Lassell (britt); upptäckte Hyperion samma natt 1848. | other: G. P. Bond (amerikan) och William Lassell (britt); upptäckte Hyperion samma natt 1848. |
| Planetary Features 032 | `793ac6d9658ca2178c1bc54c89379b0a` | A Saracen lord, killed by Archbishop Turpin. | other: En saracensk härskare, dödad av ärkebiskop Turpin. | other: Saracensk härskare, dödad av ärkebiskop Turpin. |
| Planetary Features 032 | `65b4779fc03f8a71cd6b84921f8a0e2b` | Escremiz of Valterne; volunteered to fight at Roncevaux Pass; killed by Engelier in the first battle. | other: Escremiz av Valterne; anmälde sig frivilligt till strid vid Roncevauxpasset; dödades av Engelier i första slaget. | other: Escremiz från Valterne; anmälde sig frivilligt till strid vid passet vid Roncevaux och dödades av Engelier i första slaget. |
| Planetary Features 032 | `16fda9e7a66cddb1576bd6f46739fb3e` | French count; stepfather of Roland; brother-in-law of Roland’s uncle Charlemagne; betrays Roland and the French rear guard to Marsilion. | other: Fransk greve; styvfar till Roland; svåger till Rolands farbror Karl den store; förråder Roland och den franska eftertruppen till Marsilion. | other: Fransk greve; Rolands styvfar och svåger till Karl den store, Rolands farbror; förråder Roland och den franska eftertruppen åt Marsilion. |
| Planetary Features 032 | `a2d46f1d1b8f04228324187901cf4358` | One of Twelve Peers, the Gascon of Bordeaux; the most valiant knight, killed by Climborin in the first battle. | other: En av de tolv pärerna, gaskognaren från Bordeaux; den tappraste riddaren, dödad av Climborin i det första slaget. | other: En av Karl den stores tolv paladiner, mannen från Gascogne som bodde i Bordeaux; den tappraste riddaren, dödad av Climborin i första slaget. |
| Planetary Features 032 | `b643d21ca9c8c4136ee425c0adfce61d` | Marsilion’s nephew, killed by Roland in the first battle. | other: Marsilions brorson, dödad av Roland i det första slaget. | other: Marsilions brorson, dödad av Roland i första slaget. |
| Planetary Features 032 | `8927c08bbc2317bfee879f2211228d6a` | Aceline of Gascony, one of the Twelve Peers, the council of King Charles. | other: Aceline av Gascogne, en av de tolv kamraterna, kung Karls råd. | other: Aceline från Gascogne, en av kung Karls tolv paladiner och rådgivare. |
| Planetary Features 032 | `6476bb1e5d9cc5a7631df5fd39cdae52` | A Saracen lord from Brigale; killed by Gerin in the first battle. | other: En saracensk härskare från Brigale; dödad av Gerin i första slaget. | other: Saracensk härskare från Brigale, dödad av Gerin i första slaget. |
| Planetary Features 033 | `7d45ebd970211ae5e9f5e6138bd3c5d2` | A Saracen lord; killed by Oliver. | other: En saracensk härskare; dödad av Oliver. | other: Saracensk härskare; dödad av Oliver. |
| Planetary Features 033 | `1117d390f967ecfef7a9059749e8316b` | A Saracen king from Lycia; leader in Baligant’s army. | other: En saracensk kung från Lykien; ledare i Baligants armé. | other: Saracensk kung från Lykien; ledare i Baligants armé. |
| Planetary Features 033 | `0f81c8ae1f77ade95f7cf0aa46e12d9d` | Saracen lord and emissary to Charles. | other: Saracensk härskare och sändebud till Karl. | other: Saracensk härskare och sändebud till Karl den store. |
| Planetary Features 033 | `af6ce727e556c0692bf244653fc19435` | One of the Twelve Peers; kills Malprimis; killed by Grandoyne. | other: En av de tolv pärerna; dödar Malprimis; dödas av Grandoyne. | other: En av Karl den stores tolv paladiner; dödar Malprimis och dödas själv av Grandoyne. |
| Planetary Features 033 | `6564fdfb9c07d88c37213ab5f9c9e0be` | Frankish baron, one of the Twelve Peers. | other: Frankisk baron, en av de tolv pärerna. | other: Frankisk baron, en av Karl den stores tolv paladiner. |
| Planetary Features 033 | `65fcb215524fd8870ceda2e85792bb54` | Johun of Outremer; Saracen lord and emissary to Charles. | other: Johun av Outremer; saracensk härskare och sändebud till Karl. | other: Johun från Outremer; saracensk härskare och sändebud till Karl den store. |
| Planetary Features 033 | `278a36ebceaaad132203e836b0473901` | Saracen lord from Seville; volunteered to fight at Roncevaux Pass. | other: Saracensk härskare från Sevilla; anmälde sig frivilligt till strid vid Roncevauxpasset. | other: Saracensk härskare från Sevilla; anmälde sig frivilligt till strid vid passet vid Roncevaux. |
| Planetary Features 033 | `87f48da4b0235c8f5e0902db7366a9b0` | King Charles’ wisest counselor. | other: Kung Karls klokaste rådgivare. | other: Karl den stores klokaste rådgivare. |
| Planetary Features 033 | `805108cf492b18202f5f7b962b9326ae` | Shares command of Charlemagne’s sixth division; leader of part of the 5th column. | other: Delar befälet över Charlemagnes sjätte division; ledare för en del av femte kolonnen. | other: Delar befälet över Karl den stores sjätte division och leder en del av den femte stridskolonnen. |
| Planetary Features 033 | `62b78cfff0cb9eef1eaad6c17f56a247` | Pinabel of Sorence, a French baron, Ganelon's kinsmen and skilled speaker. Large and powerful, he agrees to fight Thierry to settle the issue of Ganelon's guilt and he lost the judicial combat. | other: Pinabel av Sorence, en fransk baron, Ganelons släkting och skicklig talare. Stor och mäktig går han med på att slåss mot Thierry för att avgöra frågan om Ganelons skuld och han förlorade den rättsliga striden. | other: Pinabel från Sorence, en fransk baron, släkting till Ganelon och skicklig talare. Han är stor och stark och går med på att möta Thierry i rättslig duell för att avgöra frågan om Ganelons skuld, men förlorar duellen. |
| Planetary Features 033 | `2276247f7fdc6e1d8c2b73e5b26d7370` | A French baron; takes Roland’s place at vanguard of Charlemagne’s forces; leads first column. | other: En fransk baron; tar Rolands plats i förtruppen för Karl den stores styrkor; leder första kolonnen. | other: Fransk baron; tar Rolands plats i Karl den stores förtrupp och leder den första kolonnen. |
| Planetary Features 033 | `7cf4c58449dd51ee77ffa07ee45e6764` | Saracen lord, one of the Saracen Twelve Peers. | other: Saracensk lord, en av Saracenernas tolv pärer. | other: Saracensk härskare, en av saracenernas tolv paladiner. |
| Planetary Features 033 | `203734f71f3c1f7383f7f2abaf2e63a0` | French baron, Duke of Burgundy; one of the Twelve Peers; killed by Valdebron. | other: Fransk baron, hertig av Burgund; en av de tolv pärerna; dödad av Valdebron. | other: Fransk baron och hertig av Burgund; en av Karl den stores tolv paladiner; dödad av Valdebron. |
| Planetary Features 033 | `3caa62c70a30eea89fffb4e35adfb341` | French knight; Duke of Argonne; brother of Godefroy, Charlemagne’s standard bearer. At Ganelon's trial, Thierry alone insists on Ganelon's guilt. | other: Fransk riddare; hertig av Argonne; bror till Godefroy, Karl den stores fanbärare. Vid Ganelons rättegång är Thierry ensam om att insistera på Ganelons skuld. | other: Fransk riddare och hertig av Argonne; bror till Godefroy, Karl den stores fanbärare. Vid Ganelons rättegång är Thierry ensam om att hävda att Ganelon är skyldig. |
| Planetary Features 033 | `ba5892777bd0e3a1000e487f68b8ed6f` | Tibbald of Reims; French baron; guarded French dead at Roncevaux. | other: Tibbald av Reims; fransk baron; bevakade franska döda vid Roncevaux. | other: Tibbald från Reims; fransk baron; vaktade de stupade fransmännen vid Roncevaux. |
| Planetary Features 033 | `46b03c34fed04323e988a31224a53d72` | A Saracen lord; killed by Gerin and Gerier in the first battle. | other: En saracensk härskare; dödad av Gerin och Gerier i den första striden. | other: Saracensk härskare; dödad av Gerin och Gerier i första slaget. |
| Planetary Features 033 | `bebe92837a368806260c96a78f6af52c` | Leader in Baligant’s army; king of Persia; killed by Rabel. | other: Ledare för Baligants armé; kung av Persien; dödad av Rabel. | other: Ledare i Baligants armé; persisk kung; dödad av Rabel. |
| Planetary Features 033 | `2545552e609f877d85a0da6f8d6b1ee5` | A Saracen baron; count of Tortelosa; killed by Oliver in the first battle. | other: En saracensk baron; greve av Tortelosa; dödad av Oliver i det första slaget. | other: Saracensk baron och greve av Tortelosa; dödad av Oliver i första slaget. |
| Planetary Features 033 | `88dab6b4b1d30077bab25004ee65f50b` | Saracen lord, gave his sword to Ganelon. | other: Saracen herre, gav sitt svärd till Ganelon. | other: Saracensk härskare som gav sitt svärd till Ganelon. |
| Planetary Features 033 | `4d1a15f2bc1f6d7ad908a88ffceade32` | One of the Twelve Peers; kills Turgis; killed by Malquiant. | other: En av de tolv kamraterna; dödar Turgis; dödas av Malquiant. | other: En av Karl den stores tolv paladiner; dödar Turgis och dödas själv av Malquiant. |
| Planetary Features 034 | `c68b9df6abcc10d69a74a4d857a7ff99` | French baron; murdered near Haltile with his brother Basan while serving as ambassador to Marsilion. | other: Fransk baron; mördad nära Haltile tillsammans med sin bror Basan när han tjänstgjorde som ambassadör i Marsilion. | other: Fransk baron, mördad nära Haltile tillsammans med sin bror Basan när han var sändebud hos Marsilion. |
| Planetary Features 034 | `9df53cb2db637c4b371f26119e8b4c5f` | A French baron; killed by Marsilion. | other: En fransk baron; dödad av Marsilion. | other: Fransk baron, dödad av Marsilion. |
| Planetary Features 034 | `d4f3c5ef4ad60fdafe2ba7cca404206d` | Queen of Saragossa, wife of Marsilion. | other: Drottning av Saragossa, hustru till Marsilion. | other: Drottning av Saragossa, Marsilions hustru. |
| Planetary Features 034 | `8b7228727bd25c43bfd325170879cc3c` | Saracen lord; volunteered to fight at Roncevaux Pass; killed Archbishop Turpin in the first battle. | other: Saracensk härskare; anmälde sig frivilligt till strid vid Roncevauxpasset; dödade ärkebiskop Turpin i första slaget. | other: Saracensk härskare; anmälde sig frivilligt till strid vid passet vid Roncevaux och dödade ärkebiskop Turpin i första slaget. |
| Planetary Features 034 | `d861ad98778f551dd175ec1efd97aab0` | Roland's friend; mortally wounded by Marganice. | other: Rolands vän; dödligt sårad av Marganice. | other: Rolands vän, dödligt sårad av Marganice. |
| Planetary Features 034 | `a53be5a40e29ad0b3021dbcbd1115983` | One of twelve peers; killed Estramarin; killed by Grandoyne. | other: En av tolv jämlikar; dödad av Estramarin; dödad av Grandoyne. | other: En av de tolv paladinerna; dödade Estramarin och dödades själv av Grandoyne. |
| Planetary Features 034 | `b75274e30a574aa4ceda044ae5c32e00` | One of 12 peers, killed by Marsilion. | other: En av 12 jämnåriga, dödad av Marsilion. | other: En av Karl den stores tolv paladiner, dödad av Marsilion. |
| Planetary Features 034 | `aca9beedd50fc9e471d71cf4c7d87f8f` | French baron; Murdered while serving as Ambassador of Marsilon. | other: Fransk baron; Mördad när han tjänstgjorde som ambassadör i Marsilon. | other: Fransk baron, mördad när han tjänstgjorde som Marsilions sändebud. |
| Planetary Features 034 | `c911c1c4b5c4f924f4015dabcf6ae4c0` | Guarded French dead; became leader of Charlemagne's 2nd column. | other: Vaktade franska döda; blev ledare för Karl den stores 2:a kolonn. | other: Vaktade de stupade fransmännen; blev befälhavare för Karl den stores andra kolonn. |
| Planetary Features 034 | `e37e70a0a66b4334d26cba1adab61049` | Emir of Babylon; Marsilion enlisted his help against Charlemagne. | other: Emir av Babylon; Marsilion anlitade hans hjälp mot Karl den store. | other: Emir av Babylon; Marsilion bad honom om hjälp mot Karl den store. |
| Planetary Features 034 | `0f19c8ea8751a0d8188bab3240179310` | Emperor of France and Germanic nations; his forces fought the Saracens in Spain. | other: Kejsare över Frankrike och de germanska nationerna; hans styrkor stred mot saracenerna i Spanien. | other: Kejsare över Frankrike och de germanska folken; hans styrkor stred mot saracenerna i Spanien. |
| Planetary Features 034 | `7dccd0c2c40e49675b498d1f684a9d07` | Standard bearer of Charlemagne; brother of Tierri, Charlemagne's defender against Pinabel. | other: Karl den stores fanbärare; bror till Tierri, Karl den stores försvarare mot Pinabel. | other: Karl den stores fanbärare och bror till Tierri, som försvarade kejsaren mot Pinabel. |
| Planetary Features 034 | `78db47ebb0ea049bac2edd0462a4b45d` | Son of Cappadocian King Capuel; killed Gerin, Gerier, Berenger, Guy St. Antoine, Duke Astorge; killed by Roland. | other: Son till den kappadokiske kungen Capuel; dödade Gerin, Gerier, Berenger, Guy St Antoine, hertig Astorge; dödades av Roland. | other: Son till den kappadokiske kungen Capuel; dödade Gerin, Gerier, Berenger, Guy St Antoine och hertig Astorge; dödades av Roland. |
| Planetary Features 034 | `a57a47e6dee7ae404f03b4b8fc1515f5` | Joint Commander of Charlemagne's Eighth Division. | other: Befälhavare för Charlemagnes åttonde division. | other: Delade befälet över Karl den stores åttonde division. |
| Planetary Features 034 | `3eda9484f18c01f5060e1668b503e878` | Saracen king of Spain; Roland wounds him and he died of wound later. | other: Saracen kung av Spanien; Roland sårar honom och han dog av sår senare. | other: Saracensk kung av Spanien; Roland sårade honom och han dog senare av sina sår. |
| Planetary Features 034 | `a5a402d99ae8f489899fe70dcba36ff6` | Guarded French dead while Charlemagne pursued Saracen forces. | other: Skyddade franska döda medan Karl den store förföljde saracenska styrkor. | other: Vaktade de stupade fransmännen medan Karl den store förföljde saracenernas styrkor. |
| Planetary Features 034 | `18bea78f1ce2a18ec6d5bbc37dbc7036` | Dane who led 3rd column in Charlemagne's army against Baligant's forces. | other: Dansk som ledde 3:e kolonnen i Karl den stores armé mot Baligants styrkor. | other: Dansk som ledde den tredje kolonnen i Karl den stores armé mot Baligants styrkor. |
| Planetary Features 034 | `358f4d0655ed7f5a3d2c9e786e3c9e02` | One of twelve peers; guarded French dead while Charlemagne pursued Saracen forces; sixth column leader. | other: En av tolv jämlikar; vaktade franska döda medan Karl den store förföljde saracenska styrkor; ledare för sjätte kolonnen. | other: En av Karl den stores tolv paladiner; vaktade de stupade fransmännen medan Karl den store förföljde saracenerna; ledde den sjätte kolonnen. |
| Planetary Features 034 | `f412d5d268b12ab207aca30d5050bb17` | Archbishop of Rheims in Song of Roland. | other: Ärkebiskopen av Reims i Rolands sång. | other: Ärkebiskop av Reims i Rolandssången. |
| Planetary Features 034 | `d4dd06c8030eefe54cbb9c685c24338a` | Spanish town whose walls Roland had shattered. | other: Spansk stad vars murar Roland hade krossat. | other: Spansk stad vars murar Roland slog sönder. |
| Planetary Features 035 | `be8daf63516686acfc927289ea95973d` | Place in Spain near which Basan and Basilie were murdered by Marsilion. | other: Plats i Spanien i närheten av vilken Basan och Basilie mördades av Marsilion. | other: Plats i Spanien nära vilken Basan och Basilie mördades av Marsilion. |
| Planetary Features 035 | `6a329a242aa4cba72169e21cf397a9b1` | Town in southern France sacked by Roland. | other: Stad i södra Frankrike som plundrades av Roland. | other: Stad i södra Frankrike som Roland plundrade. |
| Planetary Features 035 | `d9122e2928843b6971ad5b43c0002b4c` | Town in Spain taken by Charlemagne. | other: Stad i Spanien som intas av Karl den store. | other: Stad i Spanien som Karl den store intog. |
| Planetary Features 035 | `d6d38bc0cbb6e504aa70c592aa72117e` | Spanish town known for blacksmiths’ work; the shield of the Saracen knight Malquiant was made there. | other: Spansk stad känd för sitt smidesarbete; saracenriddaren Malquiants sköld tillverkades här. | other: Spansk stad känd för sitt smideshantverk; den saracenske riddaren Malquiants sköld tillverkades där. |
| Planetary Features 035 | `62b127d10a5a335867f52df7f3a3374a` | Escremiz comes from this Spanish town. | other: Escremiz kommer från denna spanska stad. | other: Escremiz kommer från den här spanska staden. |
| Planetary Features 035 | `51bc3ae996392593facdc4b1ea5c8e8b` | Italian-French astronomer who discovered Iapetus in 1671, Rhea in 1672, Tethys and Dione in 1684 (1625-1712). | other: Italiensk-fransk astronom som upptäckte Iapetus 1671, Rhea 1672, Tethys och Dione 1684 (1625–1712). | other: Italiensk-fransk astronom som upptäckte Iapetus 1671, Rhea 1672 samt Tethys och Dione 1684 (1625–1712). |
| Planetary Features 035 | `20df68d18442ab55dc0a55822ade466c` | Town held by Marsilion, eventually taken by the French. | other: Stad som hölls av Marsilion och som till slut intogs av fransmännen. | other: Stad som Marsilion behärskade men som till slut intogs av fransmännen. |
| Planetary Features 035 | `8e94ffe6a12d34376b34cf94aa341636` | Pass where Roland and his forces were ambushed by the Saracens. | other: Pass där Roland och hans styrkor hamnade i bakhåll för saracenerna. | other: Pass där saracenerna låg i bakhåll för Roland och hans styrkor. |
| Planetary Features 035 | `b5e899b92fa57dedc7391e38fe1d2b86` | Flooded cave (known as the Blue Grotto) on the island of Capri in southern Italy. | other: Översvämmad grotta (känd som Blå grottan) på ön Capri i södra Italien. | other: Översvämmad grotta, känd som Blå grottan, på ön Capri i södra Italien. |
| Planetary Features 035 | `455cb021d3245ae895c43aba9d5ffad7` | Cave in the Muller Range of Papua New Guinea. | other: Grotta i Muller Range i Papua Nya Guinea. | other: Grotta i Mullerbergen i Papua Nya Guinea. |
| Planetary Features 035 | `810de0b969de7abc11a71747c18bd272` | Lava tube in the Republic of Korea. | other: Lavarör i Republiken Korea. | other: Lavatunnel i Republiken Korea. |
| Planetary Features 035 | `1a6e7b22ebb5ecf8b211a7afe983ee6c` | Cave in Puglia region, Italy. | other: Grotta i regionen Puglia, Italien. | other: Grotta i regionen Apulien i Italien. |
| Planetary Features 035 | `e21f8a6d058327c2936afbb7b66c25e5` | Site where Peking Man was discovered. | other: Plats där Pekingmannen upptäcktes. | other: Plats där Pekingmänniskan upptäcktes. |
| Planetary Features 035 | `684cc2ca521d5c662eca14807d4bf0b9` | Lava tube in Hawaii. | other: Lavarör på Hawaii. | other: Lavatunnel på Hawaii. |
| Planetary Features 035 | `487e5625b28f176cbf7909b9f68ed09c` | Cave in Carlsbad National Park, New Mexico. | other: Grotta i Carlsbad National Park, New Mexico. | other: Grotta i Carlsbad nationalpark i New Mexico. |
| Planetary Features 035 | `2542883d35ad18df6258b687d9b642ad` | Cave in France noted for its prehistoric paintings. | other: Grotta i Frankrike som är känd för sina förhistoriska målningar. | other: Grotta i Frankrike, känd för sina förhistoriska målningar. |
| Planetary Features 035 | `71a9949b04c7f9fc690fca74c16bd954` | Mammoth | other: Mammut | other: Mammoth |
| Planetary Features 035 | `5a5ed9dab29b7727bba7009d2b8301c5` | Peacock | other: Påfågel | other: Peacock |
| Planetary Features 036 | `e2a9efe6e4936dd0ea920bcabb5cd8f4` | Cave with underground river in France. | other: Grotta med underjordisk flod i Frankrike. | other: Grotta med en underjordisk flod i Frankrike. |
| Planetary Features 036 | `36c41b9c922217e293ae823ce78dd48e` | Karst cave in Sulmona, Italy. | other: Karstgrotta i Sulmona, Italien. | other: Karstgrotta i Sulmona i Italien. |
| Planetary Features 036 | `bd5c438b4ebb67604dd234f1260c7c7e` | Lava tube in Spain. | other: Lavarör i Spanien. | other: Lavatunnel i Spanien. |
| Planetary Features 036 | `493d76ba5a07736620db1d3ee1176060` | Lava tube from Undara Volcano, North Queensland, Australia. | other: Lavarör från vulkanen Undara i norra Queensland, Australien. | other: Lavatunnel från vulkanen Undara i norra Queensland i Australien. |
| Planetary Features 036 | `e56b89629e436920b0bf26db3158094c` | Tim E.; Galileo imaging team member (d. 1989). | other: Tim E.; medlem i Galileos avbildningsteam (död 1989). | other: Tim E.; medlem av Galileos bildteam (död 1989). |
| Planetary Features 036 | `bc849a853c7c05c57e7f6be14e302019` | Palisa Regio | other: Palisa region | other: Palisa Regio |
| Planetary Features 036 | `e89a1daae4457aae0cc1f8c3dad188cb` | Johann; Austrian astronomer, discovered Ida (1848-1925). | other: Johann; österrikisk astronom, upptäckte Ida (1848–1925). | other: Johann; österrikisk astronom som upptäckte Ida (1848–1925). |
| Planetary Features 036 | `52ef6c637f948ef4e25832cb0e986ee1` | Place where Palisa (discoverer of Ida) observed. | other: Plats där Palisa (upptäckaren av Ida) observerade. | other: Plats där Palisa gjorde observationer. |
| Planetary Features 036 | `ca372f89445f3a7a234ad76ce514f799` | Where Palisa discovered Ida. | other: Där Palisa upptäckte Ida. | other: Plats där Palisa upptäckte Ida. |
| Planetary Features 036 | `1846ad537f02d308df7da901aa170cbe` | Hawaiian thunder god. | other: Hawaiiansk åskgud. | other: Hawaiisk åskgud. |
| Planetary Features 036 | `c4d86ac770e5b06b01c5a55be67edab1` | Chinese sun goddess, “Mother of the Ten Suns.” | other: Kinesisk solgudinna, ”De tio solarnas moder”. | other: Kinesisk solgudinna, ”de tio solarnas moder.” |
| Planetary Features 036 | `13b2162e3af3bf315694165bdc585ae6` | Hawaiian goddess of the volcano. | other: Hawaiiansk gudinna för vulkanen. | other: Hawaiisk vulkangudinna. |
| Planetary Features 036 | `67cb2df3f04fc8506883ed2198028526` | Icelandic volcano god. | other: Den isländska vulkanens gud. | other: Isländsk vulkangud. |
| Planetary Features 036 | `603627c3b31fb3df9e2e99a5d223703a` | Sumero-Akkadian fire god. | other: Sumero-Akkadisk eldgud. | other: Sumero-akkadisk eldgud. |
| Planetary Features 036 | `b1207dc9379ba2d1c0e44c6bf94c487d` | Norse god of thunder. | other: Nordisk gud för åska. | other: Nordisk åskgud. |
| Planetary Features 036 | `f3b67afab18835c172a2a7837cad7bd9` | Georgian god of fire. | other: Georgisk gud för eld. | other: Georgisk eldgud. |
| Planetary Features 036 | `4ec6fe4d46e36f36e2307716ee5af46a` | Babylonian sun, corn, and war god. | other: Babylonisk sol-, majs- och krigsgud. | other: Babylonisk sol-, spannmåls- och krigsgud. |
| Planetary Features 036 | `4b28d16e12233553292fa73b4c4f214e` | Hawaiian demigod who sought fire from Mafuike. | other: Hawaiiansk halvgud som sökte eld från Mafuike. | other: Hawaiisk halvgud som sökte eld hos Mafuike. |
| Planetary Features 036 | `cde51a98b67f4dad179794c1089fde30` | Timor Island (Indonesia) sun god. | other: Timor Island (Indonesien) solgud. | other: Solgud på ön Timor i Indonesien. |
| Planetary Features 036 | `eb7fe3de03896d4c16d0a0907f0b0c0c` | Araucanian (Chile/Argentina) thunder, fire, and volcano god. | other: Araukanisk (Chile/Argentina) åsk-, eld- och vulkangud. | other: Åsk-, eld- och vulkangud i araukansk kultur i Chile och Argentina. |
| Planetary Features 037 | `2859c8ae63bc7c82e4d2bb00b988c22f` | Guarani (Brazil) sun god. | other: Guarani (Brasilien) sun god. | other: Guaranifolkets solgud i Brasilien. |
| Planetary Features 037 | `5cc2dc5b4929c73b228e3796a2518e37` | Where Io passed by in her wanderings. | other: Där Io gick förbi på sina vandringar. | other: Plats som Io passerade under sina irrfärder. |
| Planetary Features 037 | `c149211b31610a1c874e6ef18a0cb1f7` | Haitian voodoo thunder spirit. | other: Haitisk voodoo åskande ande. | other: Haitisk vodouande förknippad med åska. |
| Planetary Features 037 | `7722539d5f2fc57efa232b480dbe0c5a` | Teutonic god of thunder. | other: Teutonisk åskgud. | other: Germansk åskgud. |
| Planetary Features 037 | `de938ad784ccfa48b3773a1f924e4186` | Chinese goddess of thunder. | other: Kinesisk gudinna för åska. | other: Kinesisk åskgudinna. |
| Planetary Features 037 | `3b652b36de9c14f25230803d5705cdd9` | Hottentot (southern Africa) supreme being, associated with thunder. | other: Hottentot (södra Afrika) högsta varelse, förknippad med åska. | other: Khoikhoifolkets högsta väsen i södra Afrika, förknippat med åska. |
| Planetary Features 037 | `21e41e93e4aa09b512ec354fbb2d0db4` | Aztec cloud-serpent, a storm god who uses lightning arrows as his weapon. | other: Aztekisk molnorm, en stormgud som använder blixtpilar som vapen. | other: Aztekisk molnorm och stormgud som använder blixtpilar som vapen. |
| Planetary Features 037 | `f6e46c30011a7d51afae9213c091591a` | Indian sun god and smith who forged the thunderbolt of the thunder god Indra. | other: Indisk solgud och smed som smidde åskguden Indras blixt. | other: Indisk solgud och smed som smidde Indras blixtvapen. |
| Planetary Features 037 | `f5b544e26aff92b6b39712f56e852908` | Freed Io from Argus. | other: Befriade Io från Argus. | other: Befriade Io från Argos. |
| Planetary Features 037 | `59c49c4e47464880256e9a6dfaabd96c` | The great blasphemer in Dante's “The Inferno.” | other: Den store hädaren i Dantes ”Inferno”. | other: Den store hädaren i Dantes ”Inferno.” |
| Planetary Features 037 | `677663369ce80e4706239c9c89cd7f7c` | Cast a spell on Zeus so he fell in love with Io. | other: Förtrollade Zeus så att han blev förälskad i Io. | other: Förhäxade Zeus så att han blev förälskad i Io. |
| Planetary Features 037 | `ac98c7068c2f582650b450083a9fd673` | ”Child of touch,” son of Io and Zeus. | other: "Beröringens barn", son till Io och Zeus. | other: ”Beröringens barn”, son till Io och Zeus. |
| Planetary Features 038 | `7ea7443c45334ec4c8a7c3c9c7d23c68` | Brazilian god who destroyed the world with fire and flood. | other: Brasiliansk gud som förstörde världen med eld och översvämningar. | other: Brasiliansk gud som förstörde världen med eld och översvämning. |
| Planetary Features 038 | `8212fa8b28ddc5bbc98db92f3e4aae30` | Cave where Io bore Epaphus. | other: Grottan där Io bar Epaphus. | other: Grotta där Io födde Epaphus. |
| Planetary Features 038 | `7941d5b203b1f152ae9634744e6996d1` | Māori sun hero. | other: Māoris solhjälte. | other: Maorisk solhjälte. |
| Planetary Features 038 | `905298b9a6dcf5687e92a0eba4b8d198` | Central American god who gave fire to man. | other: Centralamerikansk gud som gav eld till människan. | other: Centralamerikansk gud som gav människorna eld. |
| Planetary Features 038 | `cb77a900b4e529ab9e999fb66ef2ce01` | Name for Mt. Etna, site of Vulcan's forge in Dante's “The Inferno.” Thunderbolts from here killed Capaneus, the great blasphemer. | other: Namn på Etna, platsen för Vulcans smedja i Dantes "Inferno" Åskblixtar härifrån dödade Capaneus, den store hädaren. | other: Namn på berget Etna, där Vulcanus har sin smedja i Dantes Inferno. Åskviggar därifrån dödade Capaneus, den store hädaren. |
| Planetary Features 038 | `d7815b1fcaa9cfdec6dc025815d54c64` | Nile Montes | other: Nile Montes | other: Nilen Montes |
| Planetary Features 038 | `84e93180c8722a4f5e644b26de04c617` | Where Zeus restored Io to her human form. | other: Där Zeus återgav Io hennes mänskliga form. | other: Plats där Zeus återgav Io hennes mänskliga gestalt. |
| Planetary Features 038 | `1a6aa13cf19da3a4cd32980a5895f03d` | Io passed by here in her wanderings. | other: Io passerade förbi här på sina vandringar. | other: Io passerade här under sina irrfärder. |
| Planetary Features 038 | `3e656e5400272eba4447bc4ea52881de` | Io ended her wanderings here. | other: Io avslutade sin vandring här. | other: Här avslutade Io sina irrfärder. |
| Planetary Features 038 | `e1c3bba1e391cafb4a6b26e324e99f87` | Araucanian thunder, fire, and volcano god. | other: Araukanisk åsk-, eld- och vulkangud. | other: Mapuchefolkets åsk-, eld- och vulkangud. |
| Planetary Features 038 | `c1ed6b3c8b44c1e7e142fe52f8d12a21` | Sister of Hawaiian volcano goddess Pele. | other: Syster till den hawaiianska vulkangudinnan Pele. | other: Syster till den hawaiiska vulkangudinnan Pele. |
| Planetary Features 038 | `e951d8435bfc0bc87eed86243fcaf161` | Persian god of light. | other: Persisk gud för ljus. | other: Persisk ljusgud. |
| Planetary Features 038 | `d9239d1be125c64e98b2d6004f61a5e9` | Caucasian patron of fire. | other: Kaukasisk beskyddare av eld. | other: Eldens beskyddare i Kaukasus. |
| Planetary Features 038 | `82ebc503140e34b91298f3eee2514817` | Irish creator of fire. | other: Irländsk skapare av eld. | other: Irländsk gud som skapade elden. |
| Planetary Features 039 | `cea0f3a68aebfb0b3bca60fe3fd51f0d` | Mayan sun god. | other: Mayaindianernas solgud. | other: Mayafolkets solgud. |
| Planetary Features 039 | `8eab47d0a58535e11611bf0c495a409b` | Iroquois god of thunder. | other: Irokesernas åskgud. | other: Haudenosauneernas åskgud. |
| Planetary Features 039 | `61703c34edbe7bccc514ea9035ac8970` | Australian snake demon whose growl is thunder. | other: Australisk ormdemon vars morrande är som åska. | other: Australisk ormdemon vars morrande orsakar åska. |
| Planetary Features 039 | `53415e5d52a47c11df68e116cb4cf9be` | Hindu god of the morning sun. | other: Hinduisk gud för morgonsolen. | other: Hinduisk morgonsolsgud. |
| Planetary Features 039 | `6fb466eb0d00caaba664f29bccc48379` | Māori lightning god. | other: Māoris blixtgud. | other: Maorisk blixtgud. |
| Planetary Features 039 | `cd017242478221caae40fd366eff2236` | Greek hero, smith; father of Icarus. | other: Grekisk hjälte, smed; far till Ikaros. | other: Grekisk hjälte och smed; Ikaros far. |
| Planetary Features 039 | `b09f3818471be8c96de96399827a251f` | Caroline Islands (Micronesia) fire-bringing demigod, the great trickster, similar to Polynesian Maui. | other: Caroline Islands (Mikronesien) eldsprutande halvgud, den store lurendrejaren, liknar polynesiska Maui. | other: Karolinerna (Mikronesien): eldhämtande halvgud, en stor skälm som liknar den polynesiske Maui. |
| Planetary Features 039 | `1557b481a8a494ea2d1cea59827f7602` | Nabataean sun god. | other: Nabataeisk solgud. | other: Nabateisk solgud. |
| Planetary Features 039 | `39b111a317fb8d86306ab300e3d1b257` | Adnyamathanha (Australian Aboriginal) sun goddess. | other: Adnyamathanha (Australiens aboriginer) solgudinna. | other: Adnyamathanha-folkets solgudinna. |
| Planetary Features 039 | `3202e199bbb159e331f3fe268ad0631c` | Kamairuian (Brazil) sun god. | other: Kamairuian (Brasilien) solgud. | other: Kamaiuráfolkets solgud i Brasilien. |
| Planetary Features 039 | `c71dc04280859893cae624b3cfb3993e` | The divine smith of the Tuatha Da Danann (Celtic Ireland) for whom he forged arms. | other: Den gudomlige smeden från Tuatha Da Danann (keltiska Irland), för vilka han smidde vapen. | other: Gudomlig smed bland Tuatha Dé Danann (keltiska Irland), åt vilka han smidde vapen. |
| Planetary Features 039 | `b2825fc331a7b49e71913052d1cfcc0f` | Yolngu (Australian Aboriginal) sun goddess. | other: Yolngu (Australiens aboriginer) solgudinna. | other: Yolngufolkets solgudinna. |
| Planetary Features 039 | `09e666ed5a3bfe0a6336370d747ff3cb` | Kuikuro (group from Xingu River area of Brazil) creator god who “got fire from the sky by capturing a vulture and forcing him to bring down a burning ember.” | other: Kuikuro (grupp från Xingu-floden i Brasilien) skapargud som "fick eld från himlen genom att fånga en gam och tvinga den ner i glödande kol." | other: Kuikuro (folk från Xinguområdet i Brasilien), skapargud som ”fick eld från himlen genom att fånga en gam och tvinga den att föra ner en glödande kolbit.” |
| Planetary Features 039 | `3a3f5c5710ea768032db83cbbfd7e26c` | Igbo (Nigeria) sun god. | other: Igbo (Nigeria) solgud. | other: Igbo-folkets solgud i Nigeria. |
| Planetary Features 039 | `d4ef78b8d003a4d5019452b695844035` | Abenaki (Canada/NE USA) solar deity, an eagle whose wings open to create the day. | other: Abenaki (Kanada/NÖ USA) solgud, en örn vars vingar utvidgas för att skapa dagen. | other: Abenaki (Kanada/nordöstra USA) solväsen: en örn som öppnar vingarna för att skapa dagen. |
| Planetary Features 039 | `b3b19c1e5a4d71189423e47c853bfde6` | Mapuche (Chile/Argentina) main spirit (pillan) of sun and light. | other: Mapuche (Chile/Argentina) huvudande (pillan) till solen och ljuset. | other: Mapuchefolkets främsta sol- och ljusande (pillan). |
| Planetary Features 039 | `87de9ea6614ba93ff204dbf4c667c9b7` | Shinto (Japanese) god of fire. | other: Shinto (Jpana) eldgud. | other: Eldgud inom shinto (Japan). |
| Planetary Features 040 | `698931e94a31f10c70e7ccd298384e42` | !Kung (people of Sao/Bushmen group in Angola, Namibia, and Botswana) western sky sun god. | other: !Kung (folk från Sao/Bushmen-gruppen i Angola, Namibia och Botswana) solgud på västra himlen. | other: Solgud på västra himlen hos !Kung (Sao- och sanfolk i Angola, Namibia och Botswana). |
| Planetary Features 040 | `43ff104718a07b6a9af99f6ca2e19338` | Nandi (Kenya) supreme god, personified by the Sun. | other: Nandi (Kenya) högsta gud, personifierad av solen. | other: Nandifolkets (Kenya) högsta gud, personifierad i solen. |
| Planetary Features 040 | `82bb16102554131e7685836cbc6268c4` | Yukaghir (NE Siberia, Asiatic Russia) sun god. | other: Yukaghir (NE Sibirien, Asiatiska Ryssland) solgud. | other: Yukaghirernas (nordöstra Sibirien) solgud. |
| Planetary Features 040 | `a6fa7fed14601889c72c3b45ea6ca93c` | Albanian god of fire. | other: Albansk gud för eld. | other: Albansk eldgud. |
| Planetary Features 040 | `5788a5ee6ee24e98a09712d0f579b47c` | Old Syrian blacksmith god. | other: Gammal syrisk smedsgud. | other: Fornsyrisk smedsgud. |
| Planetary Features 040 | `fa4bf241aba745e0906a78c30acdddea` | Huwwara (Berbers of Libya) sun god. | other: Huwwara (berber i Libyen) solgud. | other: Huwwara, libyska berbernas solgud. |
| Planetary Features 040 | `e13b5584ca70d543b1970fab08dd7598` | Visayan (Philippines) supreme god that resides on the Kanlaon/Malaspina Volcano of Negros island. | other: Visayan (Filippinerna) högsta gud som bor på vulkanen Kanlaon/Malaspina på ön Negros. | other: Visayanfolkets (Filippinerna) högsta gud, som bor på vulkanen Kanlaon/Malaspina på ön Negros. |
| Planetary Features 040 | `5e5f823dcab030dd611760ec181024b5` | Luvian (ancient people in Anatolia, present-day Turkey) sun god. | other: Luvian (forntida folk i Anatolien, nuvarande Turkiet) solgud. | other: Luviernas (ett forntida folk i Anatolien, nuvarande Turkiet) solgud. |
| Planetary Features 040 | `b7a64d6bab29f78768cfaa1da650b8cd` | Nubian (Sudan/Egypt) sun god. | other: Nubisk (Sudan/Egypten) solgud. | other: Nubiernas (Sudan och Egypten) solgud. |
| Planetary Features 040 | `f4d2c667da4d5975f3d731f315f82f89` | Illyrian (modern-day Albania, Croatia, etc.) storm god who sends thunder and lightning. | other: Illyrisk (dagens Albanien, Kroatien m.fl.) stormgud som skickar åska och blixtar. | other: Illyrisk stormgud (dagens Albanien, Kroatien m.fl.) som sänder åska och blixtar. |
| Planetary Features 040 | `b4686830c78511eb2ec9fc2f355fe7a6` | Mongolian fire-spirit. | other: Mongolisk eldsjäl. | other: Mongoliskt eldväsen. |
| Planetary Features 040 | `1a10167157f9b171406874f398d5730e` | Louisiade Archipelago (Papua New Guinea) cultural hero, lit the first fire and scattered its ashes across the heavens to form clouds. | other: Louisiade Archipelago (Papua Nya Guinea) kulturhjälte, tände den första elden och spred dess aska över himlen för att bilda moln. | other: Louisiadearkipelagens kulturhjälte, som tände den första elden och spred askan över himlen så att molnen bildades. |
| Planetary Features 040 | `dec57574676ea174172bf485e0830299` | Shinto (Japanese) smith deity. | other: Shinto (japanska) smidesgudom. | other: Japansk smedsgud inom shinto. |
| Planetary Features 040 | `80b8c83ebe4ae762416e7829fec43f5e` | Nephew of Daedalus; also a blacksmith. | other: Systerson till Daidalos; även smed. | other: Daidalos systerson, som också var smed. |
| Planetary Features 040 | `1700d996d0b03a93401eeabe271594b2` | Pawnee (USA) sun god of the East; gives light and heat. | other: Pawnee (USA) solgud i öster; ger ljus och värme. | other: Pawneernas (USA) solgud i öster, som ger ljus och värme. |
| Planetary Features 040 | `10ca47ef62d0d4c17a68f8da25bf5c55` | Hawaiian sun god. | other: Hawaiiansk solgud. | other: Hawaiisk solgud. |
| Planetary Features 040 | `3e9649e729212d5794058ab9346579d0` | Bushman devil who represents fire. | other: Bushman-djävul som representerar eld. | other: Sanfolkens demon som förknippas med eld. |
| Planetary Features 040 | `15c3d7d9c3b82df4f9f1074f5baa2fc4` | Inca fire god. | other: Inkas eldgud. | other: Inkaernas eldgud. |
| Planetary Features 041 | `a83c9408b7d2b91190a6e9d267cd04cc` | Hopi (USA) name for the sun. | other: Hopi (USA) namn för solen. | other: Hopi (USA): namn på solen. |
| Planetary Features 041 | `a51470b6ed772f42052bf4747c86b052` | Mandan (USA) name for the sun. | other: Mandan (USA) namn för solen. | other: Mandan (USA): namn på solen. |
| Planetary Features 041 | `bb22310d364aa7e72831ef2c190372a3` | Hindu god of fire. | other: Hinduisk gud för eld. | other: Hinduisk eldgud. |
| Planetary Features 041 | `4b77eb109c9e28a023a7bb150965552b` | Hindu god of the rising sun. | other: Hinduisk gud för den uppåtgående solen. | other: Hinduisk gud för den uppgående solen. |
| Planetary Features 041 | `d51bb633e087f05eabd9ff4d554a4f50` | Ainu fire goddess. | other: Ainu eldgudinna. | other: Ainufolkets eldgudinna. |
| Planetary Features 041 | `dfc78f9e96238873e59d050bf05edbda` | Russian smith god. | other: Rysk smithgud. | other: Rysk smedsgud. |
| Planetary Features 041 | `170774e93c2e61ccd12a7338b8763d54` | Australian sky god whose voice is thunder. | other: Australisk himmelsgud vars röst är åska. | other: Australisk himmelsgud vars röst är åskan. |
| Planetary Features 041 | `161219bf09c001f93a92f803f0ffb029` | Norse sun hero. | other: Nordisk solhjälte. | other: Fornnordisk solhjälte. |
| Planetary Features 041 | `1c8a58866fe858c4cd52eb6da5ca9e5b` | Algonquin lord of eastern light, thunder, and wind. | other: Algonquin-herre över ljus, åska och vind i öster. | other: Algonquinernas herre över ljuset i öster, åskan och vinden. |
| Planetary Features 041 | `e75aab10cde99682d2bc4c2d35d5c463` | Thunder god of the Tupi-Guarani Indians of Brazil. | other: Åskgud hos Tupi-Guarani-indianerna i Brasilien. | other: Tupi-guaranifolkens åskgud i Brasilien. |
| Planetary Features 041 | `4f1dffc1a72757b7c14ebc25b9846190` | Siberian progenitor god who struck first fire. | other: Sibirisk urgud som tände den första elden. | other: Sibirisk skapargud som slog fram den första elden. |
| Planetary Features 041 | `8e29846c1dcacbaa6f73930f369e4add` | Pygmy word representing fire itself. | other: Pygméord som representerar själva elden. | other: Pygméfolkens ord för själva elden. |
| Planetary Features 041 | `5074ad7ecafb1dc1ed4304263e76a215` | Yoruba thunder god. | other: Yoruba åskgud. | other: Yorubafolkets åskgud. |
| Planetary Features 041 | `d1d36427b9e3b7a4b88633bf18dfa3a7` | Mordvinian (Russia) thunder god. | other: Mordvinian (Ryssland) åskgud. | other: Mordvinsk (Ryssland) åskgud. |
| Planetary Features 041 | `3dc69af7db2efe90f28736e237498bec` | Semangan (Malay Peninsula) thunder god. | other: Semangan (Malay Peninsula) åskgud. | other: Semangfolkets (Malackahalvön) åskgud. |
| Planetary Features 041 | `768c8a42001cad50abc37d7c18033554` | Inca sun god. | other: Inkas solgud. | other: Inkaernas solgud. |
| Planetary Features 041 | `d238d460de43e2868986dbeca0e1cda1` | Yaroro toad who lives in underworld giving mankind fire. | other: Yaroro padda som lever i underjorden och ger mänskligheten eld. | other: Yaroro-padda som lever i underjorden och ger människorna eld. |
| Planetary Features 041 | `a20a29f3fc7716a6e7ed889a611328c5` | Japanese; deity of Mt. Fujiyama. | other: Japansk; gudom över berget Fujiyama. | other: Japansk gudom knuten till berget Fujiyama. |
| Planetary Features 042 | `ec68b9a66c9cb7c69fb2284fe2fbf6f8` | African sun god associated Mt. Kilimanjaro. | other: Afrikansk solgud förknippad med Kilimanjaro. | other: Afrikansk solgud med anknytning till Kilimanjaro. |
| Planetary Features 042 | `a558ba0a1c951aab22212cac37d03934` | Phoenician chariot rider of the Sun. | other: Fenicisk vagnsryttare av solen. | other: Fenicisk solgud som färdas i vagn. |
| Planetary Features 042 | `d5fc4771abbfa80280e3dc248bbe8eb0` | Stove fire associated with Chinese god of the hearth fire. | other: Spiseld förknippad med den kinesiska guden för spiselden. | other: Spiseld kopplad till den kinesiska härdsguden. |
| Planetary Features 042 | `bb73918d0997f7971f45c5f16789f4f8` | Babylonian god of the spring sun. | other: Babylonisk gud för vårsolen. | other: Babylonisk vårsolsgud. |
| Planetary Features 042 | `c81560cdc942df08282f76f35f4d27a5` | Finnish blacksmith with supernatural creative powers. | other: Finsk smed med övernaturliga kreativa krafter. | other: Finsk smed med övernaturliga skaparkrafter. |
| Planetary Features 042 | `e7fdd3238fea2e4993cb28c9aeca8639` | Chinese god of fire. | other: Kinesisk gud för eld. | other: Kinesisk eldgud. |
| Planetary Features 042 | `9f8b436c8afb457918a602d622606cc2` | Egyptian falcon-headed solar god. | other: Egyptisk solgud med falkhuvud. | other: Egyptisk falkhövdad solgud. |
| Planetary Features 042 | `08d98502a85daf2da8433ac5d4dc1d50` | Saami-Lapp sun god. | other: Saami-Lapp solgud. | other: Samisk solgud. |
| Planetary Features 042 | `b46d90db08b339e64098c2ce869e36b7` | Hawaiian god of sunlight. | other: Hawaiiansk gud för solljus. | other: Hawaiisk gudom för solljuset. |
| Planetary Features 042 | `232d2cc53bbb2bfb327136b544b2ff0b` | Phoenician god of lightning, sun, and thunder. | other: Fenicisk gud för blixtar, sol och åska. | other: Fenicisk gud för blixtar, solen och åskan. |
| Planetary Features 042 | `c25ef1007d06a91eece49f6e2f5c34a2` | Mayan thunder and rain god. | other: Mayaindianernas åsk- och regngud. | other: Mayafolkets åsk- och regngud. |
| Planetary Features 042 | `17f710d96c7a1ad6f12ca6026576d83f` | Australian “lightning man” who made lightning and thunder by striking clouds with stone axes attached to his elbows and knees. | other: Australisk "blixtman" som skapade blixtar och dunder genom att slå mot moln med stenyxor fästa vid armbågar och knän. | other: Australisk blixtman som framkallar blixtar och åska genom att slå molnen med stenyxor fästa vid armbågarna och knäna. |
| Planetary Features 042 | `ed406cc9e0d7f6f80172271b3b5fe40a` | Inca god of thunder and lightning. | other: Inkas gud för åska och blixtar. | other: Inkaernas åsk- och blixtgud. |
| Planetary Features 042 | `43e469c98fff899b51522dead194f9ff` | Chagaba (Chibcha, Colombia) word for sun. | other: Chagaba (Chibcha, Colombia) ord för sol. | other: Chagaba (chibcha, Colombia): ord för solen. |
| Planetary Features 043 | `ff63395b65ca0f95daee8e6879bb0b56` | Bushman sun in form of man often referred to as the hunter. | other: Bushmansol i form av en man som ofta kallas jägare. | other: Sanfolkens solgud i mansgestalt, ofta kallad jägaren. |
| Planetary Features 043 | `ee38a5507f789ea186cb686a6477a372` | Sumerian sun god; means “shining”. | other: Sumerisk solgud; betyder "lysande". | other: Sumerisk solgud; namnet betyder ”lysande”. |
| Planetary Features 043 | `eecd76a71444452499d33eae67ea5184` | Hopi (USA) god of fire and death. | other: Hopi (USA), gud för eld och död. | other: Hopi (USA): gud för eld och död. |
| Planetary Features 043 | `a0b7f5be675587e781f89f5fdbc86fc3` | Egyptian god of the rising sun. | other: Egyptisk gud för den uppåtgående solen. | other: Egyptisk gud för den uppgående solen. |
| Planetary Features 043 | `667a90c597961163fc41543d5d0eaa5f` | Sioux thunder god. | other: Sioux åskgud. | other: Siouxfolkens åskgud. |
| Planetary Features 043 | `223b7e77724408869a786f453770b1f6` | Mayan sun, sky, wind and rain god. | other: Mayaindianernas sol-, himmel-, vind- och regngud. | other: Mayafolkets sol-, himmels-, vind- och regngud. |
| Planetary Features 043 | `1b0dc6b79b7bc5bf2c705cbb3f288a1a` | Chibcha sky god. | other: Chibcha himmelsgud. | other: Chibchafolkets himmelsgud. |
| Planetary Features 043 | `3d1214d011e2c12c6a910159fce4372d` | Nicaraguan smith god. | other: Nicaraguansk smithgud. | other: Nicaraguansk smedsgud. |
| Planetary Features 043 | `e63c95aceabbbcf8041e3849b19e0a5a` | Mordvinian (Russia) goddess of fire. | other: Mordvinian (Ryssland) eldgudinna. | other: Mordvinsk (Ryssland) eldgudinna. |
| Planetary Features 043 | `dad4d23c9b37f47d6c5fd3313c08c4b8` | Norse god of light. | other: Nordisk gud för ljus. | other: Fornnordisk ljusgud. |
| Planetary Features 043 | `2931010dce614ab5381df8517e7f4db7` | Aztec thunder, tornado, and war god. | other: Aztekisk åsk-, tornado- och krigsgud. | other: Aztekisk gud för åska, tromber och krig. |
| Planetary Features 043 | `fd4260d2faa3c87cbe796d2a7f8dbdb9` | Sumerian; sun god. | other: Sumerisk; solgud. | other: Sumerisk solgud. |
| Planetary Features 043 | `f1a75025c41c5c36bf9c67cf2002b460` | Yaroro (Slavic) god who, in form of a boy, gave fire to mankind. | other: Yaroro (slavisk) gud som i form av en pojke gav eld till mänskligheten. | other: Yaroro (slavisk) gud som i pojkgestalt gav människorna eld. |
| Planetary Features 043 | `3130e884da2cfe20df797be1067f6f90` | Mayan thunder god. | other: Mayaindianernas åskgud. | other: Mayafolkets åskgud. |
| Planetary Features 043 | `bd7395d6c60ebe5f86776cdc36b90d45` | Monguor word for fire or hearth. | other: Monguor ord för eld eller härd. | other: Monguorord för eld eller härd. |
| Planetary Features 043 | `77394fd641591fb29026730afb628896` | Anglo-Saxon legendary smith. | other: Anglosaxisk legendarisk smed. | other: Anglosaxisk sagosmed. |
| Planetary Features 044 | `84d77a50503c072a10c27d136367f798` | Chickasaw fire and sun god. | other: Chickasaw eld- och solgud. | other: Chickasawfolkets eld- och solgud. |
| Planetary Features 044 | `506d3c6916f3817f3e01dc2b960f7417` | Assyro-Babylonian sun god. | other: Assyro-babylonisk solgud. | other: Assyrisk-babylonisk solgud. |
| Planetary Features 044 | `494448492dc5c06320fdf5d0764bb22e` | Chinese Mother-Lightening. | other: Kinesisk moder-belysning. | other: Kinesisk blixtmoder. |
| Planetary Features 044 | `6ef22f36c5530f1b13fa61037a9abe93` | Chibcha storm god, a terrifying fire spirit who flew through the air changing men into animals. | other: Chibcha stormgud, en skräckinjagande eldande som flög genom luften och förvandlade människor till djur. | other: Chibchafolkets stormgud, ett skräckinjagande eldväsende som flög genom luften och förvandlade människor till djur. |
| Planetary Features 044 | `17d0360e67805e6a493b9db8d446c0c1` | Japanese god of rolling thunder. | other: Japansk gud för rullande åska. | other: Japansk gud för åskans dån. |
| Planetary Features 044 | `897c22439321dbcd0115b74df69ea688` | Ossetian celestial smith. | other: Ossetisk himmelsk smed. | other: Ossetisk himlasmed. |
| Planetary Features 044 | `d99bb5674b8964a2488468670fd7e55b` | Sulca (New Britain) man who brought fire. | other: Sulca (New Britain) man som förde med sig eld. | other: Sulca (Nya Britannien), en man som förde elden till folket. |
| Planetary Features 044 | `bea62fdab0507c2164b6f601ff0bfcdf` | Persian spirit of fire. | other: Persisk eldsjäl. | other: Persiskt eldväsen. |
| Planetary Features 044 | `b6da8bbb911c58ba3ca11fad222ff931` | Hawaiian demigoddess whose fingers held fire. | other: Hawaiiansk halvgudinna vars fingrar höll eld. | other: Hawaiisk halvgudinna som hade eld i fingrarna. |
| Planetary Features 044 | `05786a86ed31dd1940080f8347d467e9` | Celtic smith god. | other: Keltisk smidesgud. | other: Keltisk smedsgud. |
| Planetary Features 044 | `48b058db8702f86de2f6bdd031b66948` | Babylonian, Caananite sun god. | other: Babylonisk, kaananitisk solgud. | other: Babylonisk och kanaaneisk solgud. |
| Planetary Features 045 | `19fbccd472588b57d124bf5d2e16e940` | Lapp thunder god. | other: Lappländsk åskgud. | other: Samisk åskgud. |
| Planetary Features 045 | `c571651d14386616f25e85beba6358c8` | Qechua sun god. | other: Qechua solgud. | other: Quechua solgud. |
| Planetary Features 045 | `51a597dee0cef870857e1f239757f2b6` | Where Io was captured by Zeus. | other: Där Io blev tillfångatagen av Zeus. | other: Plats där Zeus tillfångatog Io. |
| Planetary Features 045 | `81c27903591ba23a321015856fcc56eb` | Greek; where Io was turned into a cow by Zeus and given to Hera. | other: Grekiska; där Io förvandlades till en ko av Zeus och gavs till Hera. | other: Grekisk plats där Zeus förvandlade Io till en ko och gav henne till Hera. |
| Planetary Features 045 | `3c7d5ac89e5ddcbf4cb8e0d7aa3b661b` | Greek; where Io went after the death of Argus. | other: Grekiska; dit Io tog vägen efter Argus död. | other: Grekisk plats dit Io begav sig efter Argos död. |
| Planetary Features 045 | `dca82e22e7b2375478273c415c5ad2dc` | Plain where Io was born. | other: Platta där Io föddes. | other: Slätt där Io föddes. |
| Planetary Features 045 | `b264fb98d254ba03143c4bf9f2d143f6` | ”Ford of the Cow”; Io wandered through here while trying to escape from the gadfly. | other: ”Kons vadställe”; Io vandrade genom platsen när hon försökte undkomma bromsen. | other: ”Kons vadställe”; Io passerade här när hon försökte undkomma bromsen. |
| Planetary Features 045 | `b270705101d4b4b2ae2cac2348e8bb60` | Chalybes Regio | other: Chalybes region | other: Chalybes Regio |
| Planetary Features 045 | `c3825fa4d65931c82c86dffc80ef5f82` | Greek; Io passed through here in her wanderings. | other: Grekiska; Io passerade här under sina vandringar. | other: Grekisk plats där Io passerade under sina vandringar. |
| Planetary Features 045 | `d22172bda901d288145cde953404bced` | Tarsus Regio | other: Tarsus region | other: Tarsus Regio |
| Planetary Features 045 | `81f510ce66a5e4533284df5f7e725ae3` | Bactria Regio | other: Bactria-regionen | other: Bactria Regio |
| Planetary Features 045 | `8fd3c415bbeeb2d916791c051a3119c2` | Io passed through this area of ancient Iran in her wanderings. | other: Io passerade genom detta område i det gamla Iran under sina vandringar. | other: Io färdades genom detta område i det forntida Iran. |
| Planetary Features 045 | `efa143cfe5fc1d3a0fab0b3a394737ea` | Greek; in some legends, Io was transformed there. | other: Grekisk; enligt vissa legender förvandlades Io där. | other: Grekisk plats där Io enligt vissa legender förvandlades. |
| Planetary Features 045 | `a296904afe0760979d6adf26029f0c01` | Greek; Io passed through this part of Asia Minor in her wanderings. | other: Grekiska; Io passerade genom denna del av Mindre Asien under sina vandringar. | other: Grekisk plats där Io färdades genom denna del av Mindre Asien. |
| Planetary Features 045 | `2f8351048af961fda3bb9ae8c1dd4a7c` | Illyrikon Regio | other: Illyrikon-regionen | other: Illyrikon Regio |
| Planetary Features 045 | `f286d84198ec7d72a98fe82161c74439` | Greek; Io passed through this part of Iran in her wanderings. | other: Grekiska; Io passerade genom denna del av Iran under sina vandringar. | other: Grekisk plats där Io färdades genom denna del av Iran. |
| Planetary Features 045 | `10416e948fbe994c1279d07d93270893` | Hot sulfur spring, the water of which sinful women were permitted to use in “The Inferno.” | other: Varm svavelkälla, vars vatten syndiga kvinnor tilläts använda i ”Inferno”. | other: Varm svavelkälla vars vatten syndiga kvinnor fick använda i ”Inferno” |
| Planetary Features 045 | `f2615501997768a2040f305848b52c2c` | Greek; river god, father of Io. | other: Grek; flodgud, far till Io. | other: Grekisk flodgud och Ios far. |
| Planetary Features 045 | `c778a3cf588960e72daafb1012d432c6` | Greek; name for Epaphus, son of Io and Zeus. | other: Grekiska; namn på Epaphus, son till Io och Zeus. | other: Grekisk benämning på Epafos, son till Io och Zeus. |
| Planetary Features 045 | `0bbc331ce3b6ebc0156d8798e5c00400` | Radar site in the Uchinoura Space Center in Japan. | other: Radarplats vid Uchinoura Space Center i Japan. | other: Radarstation vid Uchinoura Space Center i Japan. |
| Planetary Features 045 | `67980adbb88d78d66d81000bd0be98c7` | Place name in Sagamihara, Japan. | other: Ortnamn i Sagamihara, Japan. | other: Ortnamn i Sagamihara i Japan. |
| Planetary Features 045 | `46477bc4814f42497808344a1c0dd100` | Place name in Tokyo, where the Institute of Space and Astronautical Science is located. | other: Ortnamn i Tokyo, där Institute of Space and Astronautical Science är beläget. | other: Ortnamn i Tokyo, där Institute of Space and Astronautical Science ligger. |
| Planetary Features 046 | `e83cc0078de57f03f9c7242e4593d1e0` | City in Maryland USA, where APL/JHU is located. | other: Stad i Maryland USA, där APL/JHU är belägen. | other: Stad i Maryland, USA, där APL/JHU ligger. |
| Planetary Features 046 | `fa290fbee82abedbafbf983cc5422ffd` | Catalina | other: Catarina | other: Catalina |
| Planetary Features 046 | `768b3d0e0b2381bf13f1e28c45ea2f48` | Town in Yokohama, Japan, where a factory of NEC TOSHIBA Space Systems, Ltd. is located. | other: Stad i Yokohama, Japan, där en fabrik för NEC TOSHIBA Space Systems, Ltd. ligger. | other: Stad i Yokohama, Japan, där NEC TOSHIBA Space Systems Ltd. har en fabrik. |
| Planetary Features 046 | `aea0580b042f61870c3b0cfc8fa5e197` | An old oil platform near Kenya that served as a launch pad for Italian spacecraft. | other: En gammal oljeplattform nära Kenya som fungerat som uppskjutningsramp för italienska rymdfarkoster. | other: En gammal oljeplattform nära Kenya som användes som uppskjutningsramp för italienska rymdfarkoster. |
| Planetary Features 046 | `d5efebc8ad3e40f37d1d03d5161db426` | Place name near the Hayabusa capsule recovery site, Woomera, in Australia. | other: Ortnamn nära återvinningsplatsen för Hayabusakapseln, Woomera, i Australien. | other: Ortnamn nära platsen där Hayabusakapseln bärgades, vid Woomera i Australien. |
| Planetary Features 046 | `a515112342ce546421fb573c1d0accc2` | Ohsumi Regio | other: Ohsumi-regionen | other: Ohsumi Regio |
| Planetary Features 046 | `8e44a35ee387a1de1dbe4954dc10e393` | Lincoln Near Earth Asteroid Research program, discoverer of the asteroid Itokawa. | other: Lincoln Near Earth Asteroid Research Program, upptäckare av asteroiden Itokawa. | other: Lincoln Near Earth Asteroid Research-programmet, som upptäckte asteroiden Itokawa. |
| Planetary Features 046 | `e26f8e3fd90ca26e692d2ce45a31dea8` | Sagamihara Regio | other: Sagamihara-regionen | other: Sagamihara Regio |
| Planetary Features 046 | `85c28a293a69080f668abbe4e4c7607f` | Town in Japan where the Institute of Space and Astronautical Science is located. | other: Stad i Japan där Institutet för rymd- och astronautisk vetenskap är beläget. | other: Stad i Japan där Institutet för rymd- och astronautisk vetenskap ligger. |
| Planetary Features 046 | `df01353adffc31c3bfa9405e586460ff` | Uchinoura Regio | other: Uchinoura region | other: Uchinoura Regio |
| Planetary Features 046 | `0ba94e316a3e263e8e3ed7294892d6cb` | Twins; cousins of Gemini. | other: Tvillingar; kusiner till Gemini. | other: Tvillingar; kusiner till stjärnbilden Tvillingarna. |
| Planetary Features 046 | `830dcfbfcdc6aa16f506d82a3f322e02` | One of twin cousins of Gemini. | other: En av tvillingkusinerna till Gemini. | other: Tvillingarnas tvillingkusin. |
| Planetary Features 047 | `7ea16e4ba4ac8d93138c4d91c877ab7e` | River at the time of Lutetia, present-day Ticino River in Italy. | other: Floden vid tiden för Lutetia, nuvarande Ticino-floden i Italien. | other: Ticinofloden i Italien under Lutetias tid, nuvarande Ticino. |
| Planetary Features 047 | `434b3d9f0b7de40a3a39b9e61a19e286` | River at the time of Lutetia, present-day Seine River in France. | other: Floden vid tiden för Lutetia, nuvarande floden Seine i Frankrike. | other: Floden Seine under Lutetias tid, nuvarande Seine i Frankrike. |
| Planetary Features 047 | `81815ce689b9877715494c43a805d29a` | Hiberus Fossa | other: Fossa Hiberus | other: Hiberus Fossa |
| Planetary Features 047 | `e43b561a604fcc1824cc47944d848063` | Province of the Roman Empire at the time of Lutetia, its location corresponds to present-day eastern Switzerland and parts of the adjacent countries. | other: Provinsen tillhörde det romerska riket vid tiden för Lutetia och dess läge motsvarar dagens östra Schweiz och delar av de angränsande länderna. | other: Romersk provins under Lutetias tid; området motsvarar dagens östra Schweiz och delar av grannländerna. |
| Planetary Features 047 | `6c32dcdbb62c6e820cbae36889111d09` | Achaia Regio | other: Achaia-regionen | other: Achaia Regio |
| Planetary Features 047 | `65387acb2a99c409040a15c4412264d4` | Province of the Roman Empire at the time of Lutetia, located in ancient and present-day Greece. | other: Provins i det romerska riket vid tiden för Lutetia, belägen i antikens och dagens Grekland. | other: Romersk provins i antikens Grekland, i dagens Grekland. |
| Planetary Features 047 | `15557496942e50b68c82eecea9e0e216` | Province of the Roman Empire at the time of Lutetia, its location corresponds to present-day western Hungary and parts of the adjacent countries. | other: Provinsen tillhörde det romerska riket vid tiden för Lutetia och dess läge motsvarar dagens västra Ungern och delar av de angränsande länderna. | other: Romersk provins under Lutetias tid; området motsvarar dagens västra Ungern och delar av grannländerna. |
| Planetary Features 047 | `f5d141934871c27904b4c99593f39913` | Province of the Roman Empire at the time of Lutetia, its location corresponds to present-day Austria and a part of Slovenia. | other: Provinsen var en del av det romerska riket under Lutetia-tiden och ligger i nuvarande Österrike och en del av Slovenien. | other: Romersk provins under Lutetias tid; området motsvarar dagens Österrike och en del av Slovenien. |
| Planetary Features 047 | `6dbe3ae4d9c5b7a421be82d519fae98c` | Province of the Roman Empire at the time of Lutetia, its location corresponds to present-day southern France. | other: Provinsen var en del av det romerska riket vid tiden för Lutetia och dess läge motsvarar dagens södra Frankrike. | other: Romersk provins under Lutetias tid; området motsvarar dagens södra Frankrike. |
| Planetary Features 047 | `ee8aed025f45a49f6533fb5ff9cf7215` | Etruria Regio | other: Etruria-regionen | other: Etruria Regio |
| Planetary Features 047 | `b73601f9372cd0c02b85ff5c5aee0bba` | Province of the Roman Empire at the time of Lutetia, its location corresponds to present-day central Italy. | other: Provinsen var en del av det romerska riket vid tiden för Lutetia och dess läge motsvarar dagens centrala Italien. | other: Romersk provins under Lutetias tid, i dagens centrala Italien. |
| Planetary Features 047 | `b32e9293f8afc8dfcf9749ac701d6fa8` | Baetica Regio | other: Baetica-regionen | other: Baetica Regio |
| Planetary Features 047 | `b45af3b61ba4ce71fcb9a0acbed13b89` | Province of the Roman Empire at the time of Lutetia, its location corresponds to present-day Andalusia province, Spain. | other: Provinsen tillhörde det romerska riket vid tiden för Lutetia och dess läge motsvarar den nuvarande provinsen Andalusien i Spanien. | other: Romersk provins under Lutetias tid, i dagens Andalusien i Spanien. |

| Planetary Features 048 | `3e5092f6e08261622aa001d9de1fab25` | (Töretam) Township in Kazakhstan. | other: (Töretam) Township i Kazakstan. | other: (Töretam) Tätort i Kazakstan. |
| Planetary Features 048 | `631054799838f69f92fccb5276dbfca0` | American colonial town (North Carolina). | other: Amerikansk kolonialstad (North Carolina). | other: Amerikansk stad från kolonialtiden (North Carolina). |
| Planetary Features 048 | `738a78b1e59fa0fe94500d86773456eb` | American colonial town (New Hampshire). | other: Amerikansk kolonialstad (New Hampshire). | other: Amerikansk stad från kolonialtiden (New Hampshire). |
| Planetary Features 048 | `7a6778bd48393daa2d283063a23ba822` | Port of Hispaniola Island, Haiti. | other: Hamnen på ön Hispaniola, Haiti. | other: Hamn på Hispaniola i Haiti. |
| Planetary Features 048 | `a2e49423afb3b11b2debb2f7d0a65ef1` | Strutt, John W., third Baron Rayleigh; British physicist (1842-1919). | other: Strutt, John W., tredje baron Rayleigh; brittisk fysiker (1842–1919). | other: Strutt, John W., tredje baronen Rayleigh; brittisk fysiker (1842–1919). |
| Planetary Features 048 | `eb3be8fc757c3f4c47b181a3c5940c21` | Puerto Rican port. | other: Puerto Ricas hamn. | other: Hamn i Puerto Rico. |
| Planetary Features 048 | `e63a80d776680de8c6e4648a808fad1a` | American colonial town (Georgia). | other: Amerikansk kolonialstad (Georgia). | other: Amerikansk stad från kolonialtiden (Georgia, USA). |

| Planetary Features 049 | `9b4ff3fbe18bf840a4eceb172c88fcf6` | American colonial town (Delaware). | other: Amerikansk kolonialstad (Delaware). | other: Amerikansk stad från kolonialtiden (Delaware). |
| Planetary Features 049 | `1635d540fe99dc8ed6b7803af2b7288b` | American colonial town (South Carolina). | other: Amerikansk kolonialstad (South Carolina). | other: Amerikansk stad från kolonialtiden (South Carolina). |
| Planetary Features 049 | `153cd5a08ca1649affcba8b24f1f28bf` | G. Edward Danielson, Jr.; American Engineer (1939-2005). | other: G. Edward Danielson, Jr; amerikansk ingenjör (1939–2005). | other: G. Edward Danielson, Jr.; amerikansk ingenjör (1939–2005). |
| Planetary Features 049 | `c6cfae4cf0693bb55c50ffa74cea93ce` | Cross | other: Kors | other: Cross |

| Planetary Features 050 | `1cda37cc663b71f2b70c9bc4c04896f7` | American colonial town (Maryland). | other: Amerikansk kolonialstad (Maryland). | other: Amerikansk stad från kolonialtiden (Maryland). |
| Planetary Features 050 | `d9c5db3ce9af448c53f5e26ccf92c886` | Soviet tracking site (Soviet spelling used). | other: Sovjetisk spårningssajt (sovjetisk stavning används). | other: Sovjetisk spårningsstation (namn enligt sovjetisk stavning). |
| Planetary Features 050 | `c228bd1a2f1d368ad16250c1bd4401e4` | Goldstone | other: Guldsten | other: Goldstone |

| Planetary Features 051 | `46f767544a929bef75bbfc57540613a7` | American tracking site. | other: Amerikansk spårningssida. | other: Amerikansk spårningsstation. |
| Planetary Features 051 | `942c8ac710971a51ead1cff201c06896` | Town in the Commonwealth of the Bahamas. | other: Stad i samväldet Bahamas. | other: Stad på Bahamas. |
| Planetary Features 051 | `347339d412536fc06a598ddf70c00d24` | Republic of South Africa tracking site. | other: Republiken Sydafrikas spårningswebbplats. | other: Spårningsstation i Republiken Sydafrika. |
| Planetary Features 051 | `af3c27344bfe5b791b00490e847617d2` | Soviet mission control site. | other: Sovjetisk kontrollplats för uppdraget. | other: Sovjetisk markstation för uppdragskontroll. |
| Planetary Features 051 | `dfdef8ab2302a8c5a0d35da48d017297` | Jamaican port. | other: Jamaicansk hamn. | other: Hamn på Jamaica. |
| Planetary Features 051 | `dbeb955cdc92c4fdf60c25d4069cab69` | Mexican port. | other: Mexikansk hamn. | other: Hamn i Mexiko. |
| Planetary Features 051 | `b11e9dfdb5a2cab4348f3ec92a5fe8cb` | Portuguese port. | other: Portugisisk hamn. | other: Hamn i Portugal. |
| Planetary Features 051 | `c1de375a8dbe461f4361005d92a08f0f` | James S., Jr.; American engineer (1920-2002). | other: James S., Jr; amerikansk ingenjör (1920–2002). | other: James S., Jr.; amerikansk ingenjör (1920–2002). |
| Planetary Features 051 | `475b0f571b6e2b51f7472cbdb3e48e4b` | Pebas | other: ByggLead | other: Pebas |

| Planetary Features 052 | `7c2e588dff6a111ff391615e87babb26` | Charles F., Jr; American astronomer (1926-1986). | other: Charles F., Jr; amerikansk astronom (1926–1986). | other: Charles F., Jr.; amerikansk astronom (1926–1986). |

| Planetary Features 053 | `234bbc08d54075e66b0e204941636203` | Town in the Republic of Vanuatu. | other: Stad i republiken Vanuatu. | other: Stad i Republiken Vanuatu. |
| Planetary Features 053 | `7159e435ec54d6b3e6433cdf7a8b3d2d` | American colonial town (Virginia). | other: Amerikansk kolonialstad (Virginia). | other: Amerikansk stad från kolonialtiden (Virginia). |

| Planetary Features 054 | `3feaa6bf73a5bba7af6fa76c403cb6b5` | Ada | other: Ida | other: Ada |

Batch 055 innehöll inga ytterligare ändringar; alla 50 befintliga översättningar verifierades och markerades som granskade.

| Planetary Features 056 | `aa3e5c28de0141e4e166452ffdd1216c` | Windfall | other: Vinster | other: Windfall |
| Planetary Features 056 | `bcce3e39a1561fdf5c65e2a5d8314c34` | Wink | other: Flirta | other: Wink |
| Planetary Features 056 | `98280d5b165e08cee71d90210f17e36e` | Australian launch site. | other: Australiensisk uppskjutningsplats. | other: Australisk uppskjutningsplats. |

| Planetary Features 057 | `0a6f71b406b2e4ea1d3351af26f6c2c1` | Leon P.; French meteorologist (1855-1913). | other: Leon P.; fransk meteorolog (1855–1913). | other: Léon P.; fransk meteorolog (1855–1913). |
| Planetary Features 057 | `617db3dc19a55126d5b3df663dbba655` | Francois J.; Belgian astronomer (1846-1911). | other: Francois J.; belgisk astronom (1846–1911). | other: François J.; belgisk astronom (1846–1911). |
| Planetary Features 057 | `ef42ec2acc4dbe99be2ca197f4a411f0` | Tile | other: Sida vid sida | other: Tile |
| Planetary Features 058 | `19b508763f5cb51304d846d8761ca56f` | Troika | other: Trojka | other: Troika |
| Planetary Features 058 | `566b2f3131e12c032b84235fc8a77c86` | Troy | other: Troja | other: Troy |
| Planetary Features 058 | `7604bd5f37a71e6c11f4d8a738083ba3` | Town in Botswana. | other: Town i Botswana. | other: Stad i Botswana. |
| Planetary Features 058 | `63f4e3ee62fa932285741ee1e4e892f4` | Japanese mission control site. | other: Japansk kontrollplats för uppdraget. | other: Japansk plats för uppdragskontroll. |
| Planetary Features 058 | `1bdb2a34b9d0320bc74387e85dbe03e6` | Walter S.; American astronomer (1876-1956). | other: Walter S.; Amerikansk astronom (1876–1956). | other: Walter S.; amerikansk astronom (1876–1956). |
| Planetary Features 058 | `2320780c2299fef4662497e1f3ea2178` | Jean L.; American naturalist (1807-1873). | other: Jean L.; Amerikansk naturforskare (1807–1873). | other: Jean L.; amerikansk naturforskare (1807–1873). |
| Planetary Features 059 | `d93f3319383212189adbb16061afaac8` | Soviet builder of unmanned space stations (1914-1970). | other: Sovjetisk byggare av obemannade rymdstationer (1914–1970). | other: Sovjetisk konstruktör av obemannade rymdstationer (1914–1970). |
| Planetary Features 059 | `926cf3916f0666ff6f2d08e027de54ef` | Bahn | other: Järnväg | other: Bahn |
| Planetary Features 059 | `c42e2e5e371c9f85c4cff6ed5e23297d` | Hendrik G.; Dutch astronomer (1838-1923). | other: Hendrik G.; holländsk astronom (1838–1923). | other: Hendrik G.; nederländsk astronom (1838–1923). |
| Planetary Features 060 | `401eb58b11ce6d96f98cb376b250818b` | Basin | other: Bassäng | other: Basin |
| Planetary Features 060 | `6ed5eae1147220c36d0ef04a21ee8c1a` | Beer | other: Öl | other: Beer |
| Planetary Features 060 | `48b040be67b71cb1375c513c12602232` | Bend | other: Böj | other: Bend |
| Planetary Features 060 | `57a44ec023e2ae25b4afedb936c0e465` | Town in Namibia. | other: Town i Namibia. | other: Stad i Namibia. |
| Planetary Features 060 | `6170b663d43686de1ea2bc1742c6b9dd` | Town in New S. Wales, Australia. | other: Stad i New S. Wales, Australien. | other: Stad i New South Wales, Australien. |
| Planetary Features 061 | `3c86d8568c4b10a8152251c60aa9d557` | English port. | other: Engelsk port. | other: Hamn i England. |
| Planetary Features 061 | `30b2f69f88d8dd872786a5422373c6d8` | Broach | other: Brosch | other: Broach |
| Planetary Features 061 | `259a9ee3009c0763b5d6dee03c93c416` | German port. | other: Tysk hamn. | other: Hamn i Tyskland. |
| Planetary Features 061 | `55ea277c831a6698ae4067f8f5966658` | Brush | other: Pensel | other: Brush |
| Planetary Features 062 | `f544ef99ea0465adb615dc30826a154b` | Cave | other: Grotta | other: Cave |
| Planetary Features 062 | `6a156a55bf874833513d0cbedfbac76a` | Vicenzo; Italian astronomer (1859-1927). | other: Vicenzo; italiensk astronom (1859–1927). | other: Vincenzo; italiensk astronom (1859–1927). |
| Planetary Features 062 | `7384897a734df0cd0a51fa5ef0657c0d` | Town in the Democratic People's Republic of Korea. | other: Stad i Demokratiska Folkrepubliken Korea. | other: Stad i Nordkorea. |
| Planetary Features 062 | `f8579bf93e72a4bbe6e39d706ceb29ea` | Town in Burma. | other: Stad i Burma. | other: Stad i Myanmar. |
| Planetary Features 062 | `fe1d69fe309d243a7b9b6874c47a51ef` | Town in the Republic of Korea. | other: Stad i Republiken Korea. | other: Stad i Sydkorea. |
| Planetary Features 062 | `a0de6037a5c2ea5dad75246ed438557b` | Circle | other: Cirkel | other: Circle |
| Planetary Features 062 | `cd687da4a689fc58aab399ef23a2e007` | Cobalt | other: Kobolt | other: Cobalt |
| Planetary Features 063 | `cbaf7d4eee635874ff2d3ebabf6bab64` | Jose; Spanish astronomer (1868-1937). | other: Jose; spansk astronom (1868–1937). | other: José; spansk astronom (1868–1937). |
| Planetary Features 063 | `9624ad6cda460c091341c7146b5a811a` | Copernicus | other: Kopernikus | other: Copernicus |
| Planetary Features 063 | `d178198d64f8d1d0becd060973ff1ccc` | Cost | other: Kostnad | other: Cost |
| Planetary Features 063 | `59348370218a17bcd459c30b9c830535` | Cue | other: Ledtråd | other: Cue |
| Planetary Features 063 | `5370185b0f7e11044efda470197f7f82` | Town in Western Australia. | other: Stad i västra Australien. | other: Stad i Västaustralien. |
| Planetary Features 063 | `db41988060493890f3e8aa87a9499895` | Spanish port. | other: Spansk hamn. | other: Hamn i Spanien. |
| Planetary Features 063 | `c64123dec5a7dc659b946b4f5e5bade4` | Dank | other: Tack | other: Dank |
| Planetary Features 063 | `0cccf8a33a436588f56896315ad7dedb` | Gerard Henri; American astronomer (1918-1995). | other: Gerard Henri; amerikansk astronom (1918–1995). | other: Gérard Henri; amerikansk astronom (1918–1995). |
| Planetary Features 063 | `4b67a9325f4eae42e94c73b0a230eeef` | Dein | other: Din | other: Dein |
| Planetary Features 064 | `441762ec2496344f92c7e38276bffc7a` | Town in the Socialist Republic of Vietnam. | other: Stad i den socialistiska republiken Vietnam. | other: Stad i Vietnam. |
| Planetary Features 064 | `f0baf230ba1de1b7061769b7b8288abf` | Eagle | other: Örnen | other: Eagle |
| Planetary Features 064 | `f871c65880c95346b1e761aca6b334c7` | Leif; Norse explorer (c. 1000). | other: Leif; nordisk upptäcktsresande (ca 1000). | other: Leif; fornnordisk upptäcktsresande (omkring år 1000). |
| Planetary Features 064 | `adcf6638b256c7f0aa85fad891a99962` | Town in South Africa. | other: Town i Sydafrika. | other: Stad i Sydafrika. |
| Planetary Features 065 | `35667bde2546753f847c5a315818057f` | F.; Mexican astronomer (c. 1930). | other: F.; mexikansk astronom (född 1930). | other: F.; mexikansk astronom (cirka 1930). |
| Planetary Features 065 | `e2b8e351d3e479a395159c8dfec5deb2` | Greek astronomer (c. 408-355 B.C.). | other: Grekisk astronom (ca 408–355 f.Kr.). | other: Grekisk astronom (cirka 408–355 f.Kr.). |
| Planetary Features 065 | `08c46af54dc5c9acb9cc224fe4ffc2dd` | Faith | other: Tro | other: Faith |
| Planetary Features 065 | `734a61b0be517ec47a0d7a74897d1c8d` | Flat | other: Platt | other: Flat |
| Planetary Features 065 | `1a2b371759c0a48fa36ecebdbce76b30` | Honore; French astronomer (1755-1835). | other: Honore; fransk astronom (1755–1835). | other: Honoré; fransk astronom (1755–1835). |
| Planetary Features 065 | `0b25d6f8c137ab8d8c18c672cd394c45` | Freedom | other: Frihet | other: Freedom |
| Planetary Features 065 | `6ce25c7e97fb3070db9f61b31b9674c4` | Port of Madeira Islands. | other: Madeira Islands hamn. | other: Hamn på Madeiraöarna. |
| Planetary Features 065 | `59efeebc3aef6a9d411be60e6bd2864b` | Town in the Republic of Georgia. | other: Stad i Republiken Georgien. | other: Stad i Georgien. |
| Planetary Features 065 | `80b5efbd0a02a26fbbf31ed8331e17f3` | Euskadi (Basque) town in Spain. | other: Euskadi (baskisk) stad i Spanien. | other: Stad i Baskien (Euskadi), Spanien. |
| Planetary Features 066 | `f3d448eda7256860af75e25c325f3819` | Glide | other: Glid | other: Glide |
| Planetary Features 066 | `913aed768f01ee86dacc8fd17de37f9c` | Globe | other: Jordglob | other: Globe |
| Planetary Features 066 | `2b93e9719f0870955cd4c891135a17bf` | Gold | other: Guld | other: Gold |
| Planetary Features 066 | `8f1e91283f98a19679e0b6a75655ec82` | Golden | other: Gyllene | other: Golden |
| Planetary Features 066 | `d32b9c2d5f8fa217612bb8f067f3fde4` | town in the Republic of Georgia. | other: stad i Republiken Georgien. | other: Stad i Georgien. |
| Planetary Features 066 | `54eaf6b2b795291fc0042687f8f7762f` | Green | other: Grön | other: Green |
| Planetary Features 066 | `fbc9e6c3442826f2d1c7dc1b48b4a567` | Gulch | other: Klyfta | other: Gulch |
| Planetary Features 066 | `76aef3fcf581fade6f704ed978f7cb9a` | John B.; British physiologist-geneticist (1892-1964). | other: John B.; brittisk fysiolog-genetiker (1892–1964). | other: John B.; brittisk fysiolog och genetiker (1892–1964). |
| Planetary Features 066 | `9d5940e5930a8118ae82b294cabef6b2` | Ham | other: Skinka | other: Ham |
| Planetary Features 066 | `a0c7d8db6a8c76cdf504d149ad367b4d` | Hamelin | other: Hameln | other: Hamelin |

| Planetary Features 067 | `5c35ec528508ddf3428f387e337e5859` | Hope | other: Hopp | other: Hope |
| Planetary Features 067 | `13be4198ac16cc117baece3a158deb89` | Robert A.; American author (1907-1988). | other: Robert A.; Amerikansk författare (1907–1988). | other: Robert A.; amerikansk författare (1907–1988). |
| Planetary Features 067 | `50b029cb1a5963fd53e8c708fd39fe2a` | Greek astronomer (c. 160-125 B.C.). | other: Grekisk astronom (ca 160–125 f.Kr.). | other: Grekisk astronom (cirka 160–125 f.Kr.). |
| Planetary Features 067 | `98a1ecbe033addfb66f14eab2d6d45a6` | American mission control site. | other: Amerikansk kontrollplats för uppdraget. | other: Amerikansk uppdragskontrollcentral. |
| Planetary Features 067 | `1f3f0b19f2f79deda814cfb90b9c6f24` | Christiaan; Dutch physicist-astronomer (1629-1695). | other: Christiaan; holländsk fysiker och astronom (1629–1695). | other: Christiaan; nederländsk fysiker och astronom (1629–1695). |

| Planetary Features 068 | `b028aef5a2a05b00eb27179d37e7610b` | Town in Northwest Territories, Canada. | other: Stad i Northwest Territories, Kanada. | other: Stad i Northwest Territories i Kanada. |
| Planetary Features 068 | `abd94b5447d0305464f4675e565fe1f6` | United Kingdom tracking site. | other: Förenade kungariket spårningsplats. | other: Spårningsstation i Storbritannien. |
| Planetary Features 068 | `46454342992d9f7c3b85a8000475bca4` | Rene; French astronomer (1868-1951). | other: Rene; fransk astronom (1868–1951). | other: René; fransk astronom (1868–1951). |
| Planetary Features 068 | `671fe7747d940cf7d6ae0e33fcc7012f` | James H.; British physicist, astronomer (1877-1946). | other: James H.; brittisk fysiker, astronom (1877–1946). | other: James H.; brittisk fysiker och astronom (1877–1946). |
| Planetary Features 068 | `19116168e429bb538bf9fd8efcf049ee` | Frederick; Dutch astronomer (1808-1872). | other: Frederick; holländsk astronom (1808–1872). | other: Frederik; nederländsk astronom (1808–1872). |
| Planetary Features 068 | `aa63453bbdfe4daa8512ad0c769a6b96` | Town in Zimbabwe. | other: Town i Zimbabwe. | other: Stad i Zimbabwe. |

| Planetary Features 069 | `3059e7f0a05bd35f0e24473807524925` | Kinda | other: Ungefär | other: Kinda |
| Planetary Features 069 | `9332d73c7af7ff97e229672b3a71bdd0` | French Guianan launch site. | other: Uppskjutningsplats i Franska Guianan. | other: Uppskjutningsplats i Franska Guyana. |

| Planetary Features 070 | `7c32811c699e606c289a81da20713f96` | Chinese astronomer (c. A.D. 85). | other: Kinesisk astronom (ca 85 e.Kr.). | other: Kinesisk astronom (cirka 85 e.Kr.). |
| Planetary Features 070 | `b1313153d82396f62557b68ea37d768d` | Town in China (Chekiang). | other: Stad i Kina (Chekiang). | other: Stad i Kina (Zhejiang). |

| Planetary Features 071 | `eb0604236b0aa89344a3e818488229eb` | Named for a town in New Zealand, probably Lowburn incorrectly recorded as Lowbury. | other: Uppkallad efter en stad i Nya Zeeland, troligen Lowburn, felaktigt registrerad som Lowbury. | other: Uppkallad efter en ort på Nya Zeeland, troligen Lowburn som felaktigt registrerats som Lowbury. |
| Planetary Features 071 | `1e3724f812ffac14d7bb4936cd6dee75` | Luck | other: Lycka | other: Luck |
| Planetary Features 071 | `be3207eee78a950c8dc4d11e68aa4563` | Spanish tracking site. | other: Spansk spårningswebbplats. | other: Spansk spårningsstation. |
| Planetary Features 071 | `3e7690fddc87e357e16df4642e899722` | Fernao de; Portuguese navigator (1480-1521). | other: Fernao de; portugisisk sjöfarare (1480–1521). | other: Fernão de; portugisisk sjöfarare (1480–1521). |
| Planetary Features 071 | `eb24203ef087c893e10a60b6bc65403d` | Main | other: Huvud | other: Main |

| Planetary Features 072 | `d77ca5d9a25905e9750c0aff6578651f` | Ruined city in Syria. | other: Ruinerad stad i Syrien. | other: Ruinstad i Syrien. |
| Planetary Features 072 | `ee868107ad158e0d0f45357ec9c468c8` | Mariner | other: Sjöfarare | other: Mariner |
| Planetary Features 072 | `d529329a08b5b2e348c0942dbc6918e0` | Dean B.; American astronomer (1901-1965). | other: Dean B.; Amerikansk astronom (1901–1965). | other: Dean B.; amerikansk astronom (1901–1965). |
| Planetary Features 072 | `675ff39c65cc46069eb4094a61a0016d` | John E.; American amateur astronomer (1886-1970). | other: John E.; Amerikansk amatörastronom (1886–1970). | other: John E.; amerikansk amatörastronom (1886–1970). |
| Planetary Features 072 | `d78b0d9017cb3a7e4e381a78c7b42685` | Gaston; French astronomer (b. 1866). | other: Gaston; fransk astronom (f. 1866). | other: Gaston; fransk astronom (född 1866). |
| Planetary Features 072 | `699f9bd6b642359377ce5c7b2ba11e3d` | Town in Greece (Crete). | other: Stad i Grekland (Kreta). | other: Stad på Kreta i Grekland. |

| Planetary Features 073 | `3e695206087b3ed2ba89bbf7d6bde935` | Town in Swaziland. | other: Stad i Swaziland. | other: Stad i Eswatini. |
| Planetary Features 073 | `1853c16a7a769b36900a9e83b41d7770` | Theophile; French astronomer and meteorologist (1867-1954). | other: Theophile; fransk astronom och meteorolog (1867–1954). | other: Théophile; fransk astronom och meteorolog (1867–1954). |
| Planetary Features 073 | `67a71e7565f5a0f363de68a4565d0f8f` | Hermann J.; American geneticist (1890-1967), and Carl H.; German astronomer (1851-1925). | other: Hermann J.; amerikansk genetiker (1890–1967), och Carl H.; tysk astronom (1851–1925). | other: Hermann J.; amerikansk genetiker (1890–1967) och Carl H.; tysk astronom (1851–1925). |
| Planetary Features 073 | `7bf7dadd69e8b2c70132f2cd8ab62ec6` | Never | other: Aldrig | other: Never |
| Planetary Features 073 | `6d5ee0b87af0dead142f7b152d8f864a` | Town in the Caroline Islands (Yap). | other: Stad i Karolinska öarna (Yap). | other: Stad i Karolinerna (Yap). |

| Planetary Features 074 | `e283048edc3a91bb4458de4f569b6319` | Russian port. | other: Rysk hamn. | other: Hamn i Ryssland. |
| Planetary Features 074 | `17f26bcbc51933e928697228844a17c1` | Ore | other: Malm | other: Ore |
| Planetary Features 074 | `50ab2a226a58cb4d1715e83b2c1f672e` | Jean A.; Dutch astronomer (1827-1906). | other: Jean A.; holländsk astronom (1827–1906). | other: Jean A.; nederländsk astronom (1827–1906). |

| Planetary Features 075 | `df57be8a75a0351828660cebd737d340` | Town in China (Ningsia). | other: Stad i Kina (Ningsia). | other: Stad i Kina (Ningxia). |
| Planetary Features 075 | `d3d3cb7a3b40949e3f4bba327f36fa5e` | Plum | other: Plommon | other: Plum |
| Planetary Features 075 | `acd1f746fa8069e063b4425a00de6f13` | Town in Belarus. | other: Stad i Vitryssland. | other: Stad i Belarus. |
| Planetary Features 075 | `2ba753c9a53e32ccd63839223c68d502` | Pompeii | other: Pompeji | other: Pompeii |
| Planetary Features 075 | `9d80af93622603ab415001bdf3c5106d` | Town in Georgia. | other: Stad i Georgia. | other: Stad i Georgien. |
| Planetary Features 075 | `d91f67c206a2172b958e6218c1b8467a` | Claudius; Greco-Egyptian astronomer (c. A.D. 90-160). | other: Claudius; grekisk-egyptisk astronom (ca 90–160 e.Kr.). | other: Claudius; grekisk-egyptisk astronom (cirka 90–160 e.Kr.). |
| Planetary Features 075 | `e28da27682e93a59821f43edab43cdf1` | Quick | other: Snabbt | other: Quick |

| Planetary Features 076 | `1ba379cbab1adf474c4d990050a38128` | Town in Netherlands. Antilles (Bonaire Is). | other: Stad i Nederländerna. Antillerna (Bonaire Is). | other: Stad på ön Bonaire i Nederländska Antillerna. |
| Planetary Features 076 | `dfd855cddd9a805a08f977889c013e25` | Gene; American engineer, television producer (1921-1991). | other: Gene; amerikansk ingenjör, TV-producent (1921–1991). | other: Gene; amerikansk ingenjör och tv-producent (1921–1991). |
| Planetary Features 076 | `1acf78474efc8f4e72d1226f453614ef` | Lewis F.; British meteorologist, chemist (1881-1953). | other: Lewis F.; brittisk meteorolog, kemist (1881–1953). | other: Lewis F.; brittisk meteorolog och kemist (1881–1953). |

| Planetary Features 077 | `37f03d57bc87c59694c3a8936ca89b2d` | Carl E.; American astronomer (1934-1996). | other: Carl E.; Amerikansk astronom (1934–1996). | other: Carl E.; amerikansk astronom (1934–1996). |
| Planetary Features 077 | `194b2c9be9c685cc06bf4982b05f526e` | Say | other: Säg | other: Say |
| Planetary Features 077 | `54a9e9d4207f0f91cb7284c1eb356bac` | Marie; Polish-born French chemist (Mme P. Curie) (1867-1934). | other: Marie; polskfödd fransk kemist (Mme P. Curie) (1867–1934). | other: Marie; polskfödd fransk kemist (fru P. Curie) (1867–1934). |

| Planetary Features 078 | `b43fc24da6b7120f67f8fe9407e9cfae` | William; British geologist-engineer (1769-1839). | other: William; brittisk geolog-ingenjör (1769–1839). | other: William; brittisk geolog och ingenjör (1769–1839). |
| Planetary Features 078 | `e7a955eea37bda208efc6bad8f6c299d` | Town in China (Kiangsu). | other: Stad i Kina (Kiangsu). | other: Stad i Kina (Jiangsu). |
| Planetary Features 078 | `d46915243434549ca95aee22cdfcfcb3` | South | other: Syd | other: South |
| Planetary Features 078 | `54bbe59219fd17bfaf6d41c31c9459d6` | Spur | other: Sporre | other: Spur |
| Planetary Features 078 | `0d98391d2f2c39faf661366541cb0950` | Eduard; Austrian geologist, engineer (1831-1914). | other: Eduard; österrikisk geolog, ingenjör (1831–1914). | other: Eduard; österrikisk geolog och ingenjör (1831–1914). |
| Planetary Features 078 | `d3599d2712db827ea7c57bd8b3cc93bf` | Tak | other: Ja | other: Tak |
| Planetary Features 079 | `b22ee328bcff160a1dcba4d30069a731` | Town in Cape Verde. | other: Town i Kap Verde. | other: Stad i Kap Verde. |
| Planetary Features 079 | `9d140e5a51cd850cdb9110825d4799af` | Merton Edward; American engineer, planetary geodesist (1917-2001). | other: Merton Edward; amerikansk ingenjör, planetarisk geodesist (1917–2001). | other: Merton Edward; amerikansk ingenjör och geodet inom planetforskning (1917–2001). |
| Planetary Features 079 | `8bcedd328a1b31701e3f54194eee6de6` | Small crater within crater Airy that defines zero degrees longitude on Mars. | other: Liten krater inom krater Airy som definierar noll graders longitud på Mars. | other: Liten krater i Airy-kratern som definierar nollmeridianen på Mars. |

| Planetary Features 080 | `7351e48bfea6f5835d7f95cae0914f83` | Town in the Union of the Comoros. | other: Stad i Unionen Komorerna. | other: Stad i Komorerna. |
| Planetary Features 080 | `5d8ac3895bbadb1429b534348a19b4c7` | Village in Kerala, India. | other: By i Kerala, Indien. | other: By i Kerala i Indien. |
| Planetary Features 080 | `31a3a08c845da03205e3daeaec1fdc46` | Town in Kerala, India. | other: Stad i Kerala, Indien. | other: Stad i Kerala i Indien. |
| Planetary Features 080 | `32b34ad27de3b91910140bdc774a8d89` | Village in Saint Helena Island. | other: By i Saint Helena Island. | other: By på ön Sankta Helena. |
| Planetary Features 080 | `cf31458dae67db4e6e6b1032eeab5deb` | Village in Hao atoll, Tuamotu Archipelago, French Polynesia. | other: By i Hao-atollen, Tuamotu-arkipelagen, Franska Polynesien. | other: By på Hao-atollen i Tuamotuöarna i Franska Polynesien. |
| Planetary Features 080 | `95654ff265eb9c5b18998668ef8c7bf0` | Town in Uttar Pradesh, India. | other: Stad i Uttar Pradesh, Indien. | other: Stad i Uttar Pradesh i Indien. |
| Planetary Features 080 | `dad2e7b57b8b2ff2e060a4b19ea29f32` | Town in Bihar, India. | other: Stad i Bihar, Indien. | other: Stad i Bihar i Indien. |
| Planetary Features 080 | `cc4c559db5073be6e4cde936ad6c6554` | Nadine Gail; American planetary scientist who specialized in the impact cratering process, especially on Mars (1958-2020). | other: Nadine Gail; amerikansk planetforskare som specialiserade sig på kraterbildningsprocessen, särskilt på Mars (1958–2020). | other: Nadine Gail; amerikansk planetforskare som specialiserade sig på kraterbildning genom nedslag, särskilt på Mars (1958–2020). |
| Planetary Features 080 | `a74f951be51a6c209a99387383ba97ee` | H. Jay; American geophysicist specializing in impact cratering (1947-2020). | other: H. Jay; amerikansk geofysiker som specialiserat sig på kraternedslag (1947–2020). | other: H. Jay; amerikansk geofysiker med specialisering på kraterbildning genom nedslag (1947–2020). |
| Planetary Features 080 | `1745c197a7b682bfdd533de7dba98885` | Roman | other: Romersk | other: Roman |
| Planetary Features 080 | `adcd68a899ae1941bff878d47b28d69d` | Town in Niue. | other: Stad i Niue. | other: Stad på Niue. |
| Planetary Features 080 | `dc43b84893ac07f175e96eb2a78df54a` | Village in Bihar, India. | other: By i Bihar, Indien. | other: By i Bihar i Indien. |

| Planetary Features 080 | `77f8d2999e626f80167a60f7f5017bd8` | Town in United Arab Emirates. | other: Stad i Förenade Arabemiraten. | other: Stad i Förenade arabemiraten. |

## Källtext som behöver faktakorrigering eller precisering

Följande problem gäller källbeskrivningarna, inte svensk grammatik. Översättningen har hållits trogen där källan behöver rättas eller där underlaget inte räcker för en säker omskrivning. Några rader använder en aktuell svensk term trots att den engelska källan är inaktuell. Inga nya issue, PR eller kommentarer har skapats för Stellarium GitHub efter användarens instruktion.

- Teshub beskrivs som elamitisk i stället för hurritisk; Tashmetum tillskrivs att ha uppfunnit skriften tillsammans med Nabu; Tanit kallas assyro-babylonisk; Nabu kallas sumerisk; Lagash kallas tidigbabylonisk.
- Charlemagne anges som ”kejsare av Frankrike”, en anakronistisk beskrivning.
- Surt beskrivs som isländsk vulkangud; Maui/Mafuike-berättelsens ursprung behöver kontrolleras.
- Tsũi Goab-källan använder det nedsättande, föråldrade ”Hottentot”; Fjorgynn beskrivs kategoriskt som åskgud trots osäker/mycket indirekt källgrund.
- Gish Bar anges som babylonisk solgud, medan ORACC kopplar GIŠ.BAR till Girra, en eldgud.
- Pillan-källorna använder ”Araucanian” i stället för Mapuche. Heno använder ”Iroquois” i stället för det föredragna Haudenosaunee.
- Bila och Walu anger ”Australian Aboriginal” trots att de namnger Adnyamathanha respektive Yolngu. Kuat har stavningen ”Kamairuian” där Kamaiurá verkar avses.
- Källtexterna använder breda eller daterade etiketter som ”Bushman”, ”Pygmy”, ”Tupi-Guarani Indians”, ”Sioux”, ”Chibcha” och ”Mordvinian”; specifik grupp eller språk bör anges där källan medger det.
- Namarrkun kallas endast ”Australian lightning man” trots specifik koppling till Kunwinjku/Kuninjku. Päive kallas ”Saami-Lapp”.
- Hatchawa har den misstänkta kombinationen ”Yaroro (Slavic)”; namnet/traditionen behöver kontrolleras.
- Källan har skiljeteckensfelet ”Netherlands. Antilles”; det ska läsas ”Netherlands Antilles”.
- Tien Mu-texten stavar ”Lightening” där ”Lightning” verkar avses. Reshet-texten stavar ”Caananite” i stället för ”Canaanite”. Qechua bör vara Quechua. Babakin-beskrivningen anger ”builder” och levnadsår 1914–1970; USGS-gazetteern anger sovjetisk rymdforskare Georgii Nikolaevich (1914–1971). Cerullis namn är felstavat ”Vicenzo” i källan; det korrekta namnet är Vincenzo [Treccani](https://www.treccani.it/enciclopedia/vincenzo-cerulli_%28Enciclopedia-Italiana%29/). Källan till Comas Sola och de Vaucouleurs utelämnar accenterna i förnamnen José och Gérard; deras korrekta namnformer framgår av [USGS-gazetteern](https://planetarynames.wr.usgs.gov/Feature/1276) och [National Academy of Sciences](https://www.nationalacademies.org/read/10683/chapter/7). Ursprungsraden om Etiopien innehåller stavfelet ”Ethiopa”. Magalhães skrivs utan tilde som ”Fernao” i källan; korrekt form är Fernão. Flaugergues förnamn saknar accenten i källan ”Honore”; korrekt form är Honoré [Académie des sciences](https://www.academie-sciences.fr/pdf/dossiers/ama/astronomes.pdf).

| Planetary Features 081 | `2ed1acf5724379eaf0b907cb4647c25a` | James J.; American planetary geologist and expert on Martian meteorites (1937-2020). | other: James J.; Amerikansk planetgeologi och expert på marsianska meteoriter (1937–2020). | other: James J.; amerikansk planetarisk geolog och expert på marsmeteoriter (1937–2020). |
| Planetary Features 081 | `0e2ce2ca28f2c40e843ef5c20ad323da` | Marjorie; American electrical engineer and the first woman to manage a spacecraft launch for NASA (1930-2015). | other: Marjorie; Amerikansk elingenjör och första kvinnan som styrde en raketuppskjutning för NASA (1930–2015). | other: Marjorie; amerikansk elingenjör och den första kvinnan som ansvarade för en uppskjutning av en rymdfarkost åt NASA (1930–2015). |
| Planetary Features 081 | `2df76751690d578b803d3007484aa97d` | Town in the Northwest Territories, Canada. | other: Stad i Northwest Territories, Kanada. | other: Stad i Northwest Territories i Kanada. |
| Planetary Features 082 | `0d8a59bbcc95c957ed95c830fe72da2e` | Badwater | other: Badvatten | other: Badwater |
| Planetary Features 083 | `9027bfe95cc6d825a12b437221c44d73` | Banes | other: Baner | other: Banes |
| Planetary Features 083 | `0b3c218bbe6c782a31819e1791693706` | Village in Shouning County, Ningde City, Fujian Province, China. | other: By i Shouning County, Ningde City, Fujian-provinsen, Kina. | other: By i Shouning-häradet, Ningde stad, Fujianprovinsen i Kina. |
| Planetary Features 084 | `1a181f550c57ecd4abaee52b25ecb221` | Village in Donghai County, Lianyungang City, Jiangsu Province, China. | other: By i Donghai County, Lianyungang City, Jiangsu-provinsen, Kina. | other: By i häradet Donghai i staden Lianyungang i provinsen Jiangsu i Kina. |
| Planetary Features 084 | `95d602fe8f91edea2ab994ac85f7a2c6` | Village in Lufeng City, Guangdong Province, China. | other: By i staden Lufeng, Guangdong-provinsen, Kina. | other: By i staden Lufeng i provinsen Guangdong i Kina. |
| Planetary Features 084 | `c71778ced3d35d0791965fda85db9301` | Village in Bahrain. | other: Village i Bahrain. | other: By i Bahrain. |
| Planetary Features 084 | `8eea7b87274e44e661f85e4ff1ab1a16` | Town in Canary Islands. | other: Stad i Kanarieöarna. | other: Stad på Kanarieöarna. |
| Planetary Features 085 | `d859b9b7a88d3ab3ea35ec3aa1350394` | Piscinas | other: Fiskbassänger | other: Piscinas |
| Planetary Features 085 | `2850970c4dfb819c85adc29a5525ca9d` | Town in China (Jiangsu Province). | other: Stad i Kina (Jiangsu-provinsen). | other: Stad i provinsen Jiangsu i Kina. |
| Planetary Features 085 | `fbf73bdd3b85dacaf71a7426b2ad05c7` | Güimar | other: Güimar | other: Güímar |

| Planetary Features 086 | `e93f32e887a8f6678a404aab9573aff5` | Airy | other: Luftig | other: Airy |
| Planetary Features 086 | `366d871314e9cfd14c263a5b096d1556` | ”Deucalion's region;” Deucalion was King of Thessaly who saved himself from flood. | other: "Deucalions region;" Deucalion var kung av Thessalien som räddade sig själv från översvämning. | other: ”Deucalions region”; Deucalion var kung i Thessalien och överlevde översvämningen. |
| Planetary Features 086 | `c2ca0f1d39d270f61a4e2ec56228f7d7` | Designation of 2nd part of old feature “Nilus.” | other: Beteckning på 2:a delen av det gamla kännetecknet ”Nilus”. | other: Beteckning för den andra delen av den äldre formationen ”Nilus”. |
| Planetary Features 086 | `1e2e05760da7ea254556112dcdf6f9f4` | Country of the Aruncii (Ausones in Greek). | other: Land för Aruncii (Ausones på grekiska). | other: Aruncii-folkets land (på grekiska: Ausones). |
| Planetary Features 086 | `7a188b5896f3c8bb152c271d40ee7b96` | Amazonis | other: Amazonas | other: Amazonis |
| Planetary Features 086 | `cad1897ecb46292e433bd6945167be88` | Egyptian drug of forgetfulness. | other: Egyptisk drog för glömska. | other: Egyptiskt medel som framkallar glömska. |
| Planetary Features 086 | `5f2ef8e3fe84696ba9b540ffaeb1e095` | Named for Aonides, or Muses. | other: Uppkallad efter Aonides eller Muses. | other: Uppkallad efter Aoniderna, det vill säga muserna. |

## Källtext att rätta

Planetary Features batch 085 har strängnyckeln `Güimar` (resource string ID `fbf73bdd3b85dacaf71a7426b2ad05c7`). Den officiella stavningen av orten på Teneriffa är `Güímar`; den svenska översättningen har rättats till den formen. Källnyckeln behöver rättas uppströms. Se [Ayuntamiento de Güímar](https://www.guimar.es/).

## Kvalitetssäkring

De tidigare batcharnas QA-resultat dokumenteras per batch i granskningsartefakterna. För batch 085 lästes alla 50 svenska måltexter och granskningsflaggor tillbaka exakt från Transifex; de tre ändrade måltexterna fick inga svlang-anglicism- eller skrivregelsvarningar. Hunspell markerade endast egennamnen Piscinas, Jiangsu och Güímar. För batch 086 lästes samtliga 50 måltexter och granskningsflaggor tillbaka exakt; de sju ändrade måltexterna gav inga svlang-fynd. Hunspell-utfallet för ändringarna bestod av egennamn och antika namnformer. Batch 080 har 0 l10n-lint-fel och 0 varningar, 0 svlang-fynd och 50/50 exakt API-avläsning med granskningsflagga. Dess Hunspell-okända ord granskades manuellt som orts- och personnamn, fackförkortning eller namnled; inget vanligt svenskt ord lämnades oklart. Batcharna har noll l10n-lint-fel och noll varningar efter korrigering, noll fynd i svlang-kontrollerna och exakta API-avläsningar av måltext och granskningsflagga. Hunspell-träffar granskades manuellt som namn, etnonymer, facktermer eller möjliga ordboksord; de har inte godkänts automatiskt.

## Underlag

- Granskningsartefakter och PO/API-avläsningar: [`translations` — Stellarium Core review](https://github.com/yeager/translations/tree/main/Transifex/2026-12-12/stellarium-core).
- Granskade translation units: [`swedish-tm` — Stellarium TMX](https://github.com/yeager/swedish-tm).
- Källnoteringar och tidigare uppföljningar finns i granskningsartefakterna; existerande kommentarer är samlade i [Stellarium issue #5246](https://github.com/Stellarium/stellarium/issues/5246).

## Planetary Features batch 087

Granskade 50 rader och korrigerade 22 översättningar. Alla måltexter och granskningsflaggor lästes tillbaka exakt via API. `svlang` rapporterade inga anglicismer eller skrivregelfel. Hunspell-träffar granskades manuellt som egennamn, historiska ortnamn eller sammansättningar. Alla tio Stellarium-issues om språkfel som öppnats i samband med granskningen är stängda; inga sådana issues är öppna.

- `Classical name for present El-Mojib River, Jordan.`: `Klassiskt namn på nuvarande floden El-Mojib i Jordanien.` → `Klassiskt namn på den nuvarande floden El-Mojib i Jordanien.`
- `Latin, meaning “bright.”`: `Latin, som betyder ”ljus”.` → `Latin, ”ljus”.`
- `Named for marsh north of Mt. Helicon in Boeotia, Greece.`: `Uppkallad efter träsk norr om Mt. Helicon i Boeotia, Grekland.` → `Uppkallad efter ett träsk norr om berget Helikon i Bojotien, Grekland.`
- `Old name for Persian River Ab-I-Diz.`: `Gamla namnet på Persiska floden Ab-I-Diz.` → `Äldre namn på den persiska floden Ab-i-Diz.`
- `Name of large island in northern Europe where amber was found.`: `Namn på stor ö i norra Europa där bärnsten hittades.` → `Namn på en stor ö i norra Europa där man fann bärnsten.`
- `Biblical second River of Paradise; bordering Eden.`: `Biblisk andra flod i paradiset; gränsar till Eden.` → `Biblisk beteckning på Paradisets andra flod, som utgjorde gränsen till Eden.`
- `Means “Blaze” or “White” in Latin.`: `Betyder "flamma" eller "vit" på latin.` → `Betyder ”flamma” eller ”vit” på latin.`
- `Epithet of Zeus; for his two sanctuaries in Egypt/Arabia and Syria.`: `Epitet för Zeus; för hans två helgedomar i Egypten/Arabien och Syrien.` → `Zeus epitet efter hans två helgedomar i Egypten/Arabien respektive Syrien.`
- `”Bay of the triangle”; makes triangle with Iapygia and Oenotria.`: `"Triangelns vik"; bildar triangel med Iapygia och Oenotria.` → `”Triangelns vik”; bildar en triangel med Iapygia och Oenotria.`
- `”Thunderclap”; named for Ceraunii Mountains on coast of Epirus, Greece.`: `”Åskknall”; uppkallad efter Kerauniska bergen vid kusten i Epirus, Grekland.` → `”Åskknall”; uppkallad efter Kerauniska bergen vid Epiros kust i Grekland.`
- `Home of the blessed on western edge of world.`: `De välsignade människornas hem i världens västra utkant.` → `De saligas hem vid världens västra kant.`
- `Depression southwest of Hellespontus.`: `Depression sydväst om Hellespontus.` → `Sänka sydväst om Hellespontus.`
- `Main country of the Trojan Plain.`: `Huvudlandet på den trojanska slätten.` → `Huvudområde på den trojanska slätten.`
- `Old name for Acropolis; used to mean Athens.`: `Gammalt namn för Akropolis; användes för att beteckna Aten.` → `Äldre namn på Akropolis; användes om Aten.`
- `Hound who had 3 heads; guarded gates of hell.`: `Hund som hade 3 huvuden; vaktade helvetets portar.` → `Hund med tre huvuden som vaktade underjordens portar.`
- `Old name of island of Khalki, west of Rhodes.`: `Gammalt namn på ön Khalki, väster om Rhodos.` → `Äldre namn på ön Khalki, väster om Rhodos.`
- `Island rich in gold; region of Thailand/Malacca.`: `Guldrik ö; region i Thailand/Malacca.` → `Guldrik ö; region i Thailand och på Malackahalvön.`
- `”Golden Horn”; Byzantine Peninsula (now Turkey), or its inlet.`: `"Gyllene hornet"; Bysantinska halvön (nuvarande Turkiet), eller dess inlopp.` → `”Gyllene hornet”; den bysantinska halvön (nuvarande Turkiet) eller dess inlopp.`
- `Electra's island near River Eridanus; famous for amber formed from tears shed by Phaethon's sisters.`: `Electras ö nära floden Eridanus; känd för bärnsten som bildats av tårar som fällts av Phaethons systrar.` → `Electras ö nära floden Eridanos; känd för bärnsten som enligt myten bildades av Phaethons systrars tårar.`
- `The “Fountain of Youth;” a fountain in India.`: `"Ungdomens fontän"; en fontän i Indien.` → `”Ungdomens fontän”; en fontän i Indien.`
- `”Home of Dioscuri,” Polydeuces and Pollux; symbolic name for Sparta.`: `"Dioskuriernas hem", Polydeuces och Pollux; symboliskt namn för Sparta.` → `”Dioskubernas hem”, Polydeukes och Pollux; symboliskt namn på Sparta.`
- `Biblical fourth River of Paradise.`: `Bibliska fjärde floden i paradiset.` → `Biblisk beteckning på Paradisets fjärde flod.`

## Planetary Features batch 088

Granskade 50 rader och korrigerade 16 svenska beskrivningar. Alla 50 måltexter och granskningsflaggor lästes tillbaka exakt via Transifex-API:t. `svlang` hittade inga anglicismer eller skrivregelfel. Hunspell-träffar granskades manuellt som egennamn, historiska namn och svenska sammansättningar. Källtexten för Hesperia har den avbrutna formuleringen “The Occiden”; den svenska texten återger den avsedda betydelsen och källfelet dokumenteras här.

- `Far northern lake.`: `Fjärran norra sjön.` → `Sjön längst i norr.`
- `Region on the Po River, Italy.`: `Region vid floden Po, Italien.` → `Område vid floden Po i Italien.`
- `Present Jumna River, India.`: `Nuvarande Jumna River, Indien.` → `Floden Yamuna (även kallad Jumna) i Indien.`
- `Named for Thule; may be middle Norway; used to indicate far northern lands.`: `Uppkallad efter Thule; kan vara mellersta Norge; används för att ange långt nordliga länder.` → `Uppkallad efter Thule; kan syfta på mellersta Norge och används som beteckning för fjärran nordliga länder.`
- `”The Occiden”; name for Italy (Greek); or Spain (Roman) or West area of Ethiopians where sun sank.`: `"Occiden"; namn på Italien (grekiskt); eller Spanien (romerskt) eller Etiopiernas västra område där solen sjönk.` → `”Västerlandet”; namn på Italien i grekiska källor, på Spanien i romerska källor eller på den västra delen av Etiopien, där solen gick ned.`
- `Tigris River, Babylonia; Biblical third River of Paradise.`: `Tigrisfloden, Babylonien; den bibliska tredje paradisfloden.` → `Tigris i Babylonien; Bibelns tredje flod i paradiset.`
- `Classically, Iapygia was all of Apulia, or just the Salentine Peninsula.`: `Klassiskt sett var Iapygia hela Apulien, eller bara den salentinska halvön.` → `I klassisk tid omfattade Iapygia hela Apulien eller bara Salentohalvön.`
- `Designation of purported drowned continent south of India; also relates to lemur monkeys found on Madagascar and Sunda Islands.`: `Beteckning på en kontinent som påstås ha drunknat söder om Indien; gäller även lemurapor som finns på Madagaskar och Sundaöarna.` → `Beteckning för en förmodat sjunken kontinent söder om Indien; namnet förknippas också med lemurerna på Madagaskar och Sundaöarna.`
- `Man-eating giants who lived in the west.`: `Människoätande jättar som levde i väst.` → `Människoätande jättar som levde i väster.`
- `Area from W. Egypt to greater Syrtis.`: `Område från västra Egypten till större Syrtis.` → `Område från västra Egypten till Stora Syrten.`
- `Roman Moon goddess Luna; “Luna's Swamp,” or African Lunae Mountains where Nile was thought to originate.`: `Den romerska mångudinnan Luna; "Lunas träsk" eller de afrikanska Lunae-bergen där Nilen ansågs ha sitt ursprung.` → `Den romerska mångudinnan Luna; ”Lunas träsk” eller Lunaebergen i Afrika, där man trodde att Nilen hade sin källa.`
- `Name for Acidalian (Venusian) fountain in Boeotia where the Graces bathed.`: `Namn på Acidalian (Venusian) fontän i Boeotia där Gracerna badade.` → `Namn efter Acidaliakällan i Boiotien, där gratierna badade och som var helgad åt Venus.`
- `”South Sea”`: `"Söderhavet"` → `”Söderhavet”.`
- `”Cronian Sea”, northern part of World Sea where eternal dead calm, dangerous to ships, prevailed.`: `”Kroniska havet”, den norra delen av världshavet där evig bleke rådde, farlig för fartyg.` → `”Kronos hav”, den norra delen av världshavet där evig stiltje rådde, vilket var farligt för fartyg.`
- `Cimmerians were ancient Thracian seafarers; “far western sea” (Homer).`: `Kimmerierna var forntida thrakiska sjöfarare; "långt västerut i havet" (Homeros).` → `Kimmerierna var forntida thrakiska sjöfarare; Homeros kallade det ”det avlägsna västerhavet”.`
- `”Sea of the Sirens.”`: `"Sirenernas hav."` → `”Sirenernas hav”.`

Källnot: [USGS Gazetteer, Hesperia](https://planetarynames.wr.usgs.gov/Feature/2486) visar den avbrutna källformuleringen “The Occiden”.

## Planetary Features batch 089

Granskade 50 rader och korrigerade 20 texter. Alla 50 måltexter och granskningsflaggor verifierades genom exakt API-avläsning. `svlang` hittade inga anglicismer eller skrivregelfel. Hunspell-träffar granskades manuellt som egennamn, historiska namn och svenska sammansättningar. Den tomma måltexten för det officiella IAU-namnet `Sinus Meridiani` har fyllts med det oförändrade egennamnet; `Nektar` har återställts till IAU-namnet `Nectar`.

Källor: [USGS Gazetteer, Nectar](https://planetarynames.wr.usgs.gov/Feature/4183), [USGS Gazetteer, Sinus Meridiani](https://planetarynames.wr.usgs.gov/Feature/5568), [NE, Amu-Darja](https://www.ne.se/uppslagsverk/skola/avancerad/amu-darja).

- `”Horn of the Nile;” part of “Nulus” Canal.`: `"Nilens horn"; del av "Nulus" kanal.` → `”Nilens horn”; en del av kanalen ”Nulus”.`
- `Syrtis of the Nile; part of Nilus (Nile) Canal.`: `Syrtis of the Nile; del av Nilus (Nilen) Canal.` → `Nilens Syrtis; en del av Niluskanalen, även kallad Nilenkanalen.`
- `Land of Memnon, King of Ethiopia.`: `Memnons land, Etiopiens kung.` → `Memnons land; Memnon var kung av Etiopien.`
- `Biblical town bordering Edom.`: `Biblisk stad som gränsar till Edom.` → `Biblisk stad vid gränsen till Edom.`
- `Nectar`: `Nektar` → `Nectar`
- `Biblical; “Noah's (Region).”`: `Biblisk; "Noahs (region)."` → `Bibliskt namn på Noas område.`
- `”Snows of Olympus;” Olympus was mountain home of gods in Greece.`: `”Olympens snö”; Olympos var gudarnas bergshem i Grekland.` → `”Olympens snö”; Olympos var gudarnas hem på ett berg i Grekland.`
- `Ancient and modern Greek city.`: `Antik och modern grekisk stad.` → `Grekisk stad i både antik och modern tid.`
- `”Of Phaethon;” who recklessly drove Chariot of Sun.`: `"Av Phaethon;" som vårdslöst körde solens vagn.` → `”Phaethons”; Phaethon körde vårdslöst solens vagn.`
- `Floating island (present Delos) where Leto bore Apollo and Artemis.`: `Flytande ö (nuvarande Delos) där Leto födde Apollon och Artemis.` → `Flytande ö (dagens Delos) där Leto födde Apollon och Artemis.`
- `Lake (swamp into which Oxus River flows; i.e. Sea of Aral).`: `Sjö (träsk som floden Oxus rinner ut i, t.ex. Aralsjön).` → `Sjö (träsk som Oxusfloden mynnar ut i, det vill säga Aralsjön).`
- `Present Amoo-Darya River.`: `Nuvarande Amoo-Darya River.` → `Den nutida floden Amu-Darja.`
- `Situated near Heliopolis, Egypt; or island in Red Sea rich in frankincense, gold, silver, thus Utopia.`: `Beläget nära Heliopolis, Egypten; eller ö i Röda havet rik på rökelse, guld, silver, alltså Utopia.` → `Beläget nära Heliopolis i Egypten eller på en ö i Röda havet, rik på rökelse, guld och silver; därmed en utopi.`
- `Woman who let loose evils of world when she opened a box.`: `Kvinna som släppte lös världens ondska när hon öppnade en låda.` → `Kvinnan som släppte lös världens olyckor genom att öppna en ask.`
- `”Lake of the Phoenix;” Arabia or India.`: `"Fenix sjö"; Arabien eller Indien.` → `”Fenixsjön”; Arabien eller Indien.`
- `”Phrixus' Region;” Phrixus and sister Helle escaped sacrifice in Boeotia on back of ram with golden fleece.`: `”Frixos område”; Frixos och hans syster Helle undkom att offras i Boiotien genom att fly på ryggen av en bagge med gyllene skinn.` → `”Frixos område”; Frixos och hans syster Helle undkom offret i Boiotien genom att fly på ryggen av en bagge med gyllene skinn.`
- `Prometheus' Bay; Greek mythological character.`: `Prometheus' Bay; grekisk mytologisk figur.` → `”Prometheusviken”; Prometheus är en gestalt i grekisk mytologi.`
- `The Sea of Marmora, Asia Minor.`: `Marmorahavet i Mindre Asien.` → `Marmarasjön i Mindre Asien.`
- `Designation of first (Eastern) part of “Nilus” or Nile Canal.`: `Beteckning på den första (östra) delen av "Nilus" eller Nilenkanalen.` → `Beteckning för den första (östra) delen av den så kallade Nilenkanalen (Nilus).`
- `Sinus Meridiani`: `Sinus Meridiani` → `Sinus Meridiani`
