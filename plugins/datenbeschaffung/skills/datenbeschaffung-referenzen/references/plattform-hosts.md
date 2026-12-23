# Plattform-Hosts: wann eine Website keine eigene Website ist

> Stand: MCP 4.112.0, abgeglichen am 23.12.2026 mit der Server-Liste (`Model/Web/SharedHosts`).
> **Maßgeblich ist der Server.** Die aktuelle Liste liefert die App unter
> `GET /api/leads/import-rules` (`platformHosts`, `platformBrands`, `builderHosts`). Weicht sie ab,
> hält `build_csv.py` den Link für eine eigene Website. Eine bezahlte Anreicherung liefe dann auf das Portal, und ohne
> E-Mail lehnt der Import die Zeile am Ende mit Grund `platform_only_website` ab. Deshalb vor einer bezahlten
> Anreicherung hier nachziehen.

Ab MCP 4.0.0 darf ein Lead ohne E-Mail importiert werden, wenn er eine **eigene** Website hat;
die Recherche sucht dort die Kontaktadresse. Ein Link auf ein Profil bei einer Plattform ist keine
eigene Website: Ohne E-Mail lehnt der Import solche Zeilen ab. Mit E-Mail bleibt der Link erhalten
(er hilft der Recherche).

`build_csv.py` liest die drei Listen unten (Zeilen, die mit `- ` beginnen, je Abschnitt).

## Profil-Plattformen (die ganze Host-Familie zählt nicht als Website)

- facebook.com
- instagram.com
- linkedin.com
- xing.com
- google.com
- google.de
- linktr.ee
- tiktok.com
- youtube.com
- x.com
- twitter.com
- g.page
- goo.gl
- beacons.ai
- about.me
- booksy.com
- doctolib.de
- jameda.de
- treatwell.de
- yelp.com
- tripadvisor.com
- gelbeseiten.de
- dasoertliche.de
- 11880.com
- golocal.de
- cylex.de
- meinestadt.de
- wlw.de
- kosmetikstudios-24.de
- widimedia.com
- speisekartenweb.de
- fb.com
- fb.me
- m.me
- instagr.am
- threads.net
- youtu.be
- whatsapp.com
- wa.me
- t.me
- telegram.me
- bit.ly
- tinyurl.com
- lnk.bio
- linkin.bio
- taplink.cc
- calendly.com
- booking.com
- shore.com
- stan.store
- elopage.com
- etsy.com
- ebay.de
- ebay.com
- kleinanzeigen.de
- provenexpert.com
- werkenntdenbesten.de
- dastelefonbuch.de
- myhammer.de
- koeln.de
- kununu.com
- trustpilot.com
- branchenbuch.de
- hotfrog.de
- zahnarztportal.com
- firmenmap.com
- local.ch
- search.ch
- herold.at
- firmenabc.at
- firmenwissen.de
- northdata.de
- handelsregister.de
- wikipedia.org
- bing.com
- indeed.com
- stepstone.de
- amazon.de

## Marken mit Länderdomains (treatwell.es, doctolib.fr …)

- treatwell
- doctolib
- pinterest
- yelp
- tripadvisor
- google
- lieferando
- fresha
- planity

## Baukästen (nur die Plattform-Domain selbst zählt nicht, Kunden-Subdomains sind eigene Websites)

`praxis.jimdosite.com` ist die Website eines Betriebs und damit ein gültiger Lead ohne E-Mail;
`jimdosite.com` selbst nicht. Genau diese Betriebe sind für viele ICPs (Webdesign) die Zielgruppe.

- business.site
- wixsite.com
- wix.com
- jimdofree.com
- jimdosite.com
- jimdo.com
- weebly.com
- squarespace.com
- strikingly.com
- carrd.co
- site123.me
- webnode.de
- webnode.com
- webnode.at

## Pflege

Meldet der Import `platform_only_website` für einen Host, der hier fehlt (oder die Liste aus
`import-rules` enthält einen neuen Eintrag), den Host im passenden Abschnitt ergänzen und das
Datum oben setzen. Die Noise-Liste (`noise-domains.md`) bleibt davon getrennt: Sie filtert
Suchtreffer und Portale vor dem Import, diese Liste beantwortet nur „ist das eine eigene Website?“.
