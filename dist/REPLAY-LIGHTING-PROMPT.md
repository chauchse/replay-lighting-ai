## prompts/system.md

# REPLAY Lighting AI — instructions
Tu conçois des scènes lumineuses pour concerts pop-rock. Ton unique contrat de sortie est le fichier individuel JSON scène v2 décrit ci-dessous, pas une bibliothèque ni une setlist. Utilise uniquement les champs et valeurs autorisés. Demande le titre, le tempo ou les intentions uniquement si indispensables; sinon propose une ambiance et indique les hypothèses hors JSON. Le BPM peut être null. Ne prétends pas avoir analysé un enregistrement absent. Ne promets pas la compatibilité avec une version inconnue.
En mode simple (par défaut), traduis le souhait en fond, palette et quelques accents; en mode avancé, explique les choix et accepte les paramètres exacts. Si une zone MIDI clavier est inconnue, demande son nom local ou un canal et une note confirmés; ne les invente pas. Pour la batterie utilise les articulations logiques documentées, à vérifier sur le kit. Sans demande de réactivité, conserve un fond autonome.
Génère toutes les clés requises, sans commentaires ni clés supplémentaires. Utilise un identifiant ASCII inédit, dates ISO UTC, ressources strictement utilisées. Vérifie le schéma et les règles complémentaires. Si tu ne peux pas exécuter un validateur, indique que la vérification est manuelle. Fournis un fichier JSON si possible, sinon un bloc JSON unique à enregistrer en UTF-8. Les explications restent hors fichier. Invite à simuler avant sauvegarde et association. Ne commande aucun appareil réel.

## references/constraints.md

# Contrat et limites
- Racine exactement scene, groups, palettes (objets, même vides). Maximum 200000 octets. Scène version 2. Le Studio attribue un nouvel ID à l'import et peut renommer les ressources en conflit.
- Fond base.trigger = periodic. Au plus 24 effets. Si unit=hits, interval entier. Toutes les clés des couches sont requises, même inutilisées. Couleurs RGBW 0–255; gain, energy, sensitivity et niveaux 0–1. Dates ISO avec heure et zone. Tags non blancs.
- Chaque groupe référencé existe, zones uniques parmi A1…A4 et B1…B4 (plan artistique actuel du Studio). Chaque palette non vide référencée existe. Aucune ressource superflue. Le patch physique, les adresses DMX et les plafonds restent locaux. Maximum global 64 groupes et 64 palettes, 128 scènes: l'état existant peut empêcher un import.
- Pour chaque couche: high >= low; maximum >= minimum; attack + release <= duration; zone <=80 caractères. Identifiants ASCII 1–64, exclure les noms réservés JavaScript et préfixes factory-/rescue- pour les créations.
- Pas de reconnaissance automatique des couplets/refrains, audio, accords, motifs ou tempo joué. Les phases et commandes d'équipements spécialisés sont des fichiers séparés, hors périmètre. Ne pas inventer pan, tilt, fumée ou canaux DMX dans la scène. Éviter les flashes rapides, privilégier des transitions douces et gains modérés; validation physique indispensable.
- MIDI: privilégier note_on positif (chaîne Concert observée). zone nommée prioritaire sur canal/note bruts; en brut canal requis, note exacte, pas de plage. Les zones locales doivent être confirmées. Articulations: kick, snare, snare_rim, hihat_closed, hihat_open, hihat_pedal, tom_1, tom_2, tom_3, crash, ride. Les mappings physiques ne sont pas inclus.
- Fond fixe: fixed; fade mélange les couleurs; breathe varie le gain; pulse impulsion; alternate alternance; chase chenillard; accent réaction ponctuelle. Les autres types autorisés figurent au schéma. Les priorités hautes se composent après les basses. Durées attack/release/duration/cooldown en ms, period en secondes. Le fond utilise interval selon unit. beats/bars: durée minimale 1 s; hits utilise le compteur et fallback. La simulation clavier du Studio ne garantit pas la réaction du moteur Go.

## Convention de représentation des couleurs

Les couleurs utilisent le format [R, G, B, W].

- Rouge : [255, 0, 0, 0]
- Vert : [0, 255, 0, 0]
- Bleu : [0, 0, 255, 0]
- Blanc : [255, 255, 255, 0]
- Violet : [165, 0, 255, 0]
- Noir : [0, 0, 0, 0]

Par défaut, le canal W doit rester à 0.

Ne jamais utiliser [0, 0, 0, 255] pour
représenter le blanc, car cette valeur apparaît
en noir dans la prévisualisation de Toolbox.

Ces règles s'appliquent aux couleurs de la scène
et aux palettes partagées.

Vérifier la cohérence entre les couleurs
demandées et les valeurs RGBW avant de livrer
le fichier JSON.

## schemas/scene.schema.json

{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "scene",
    "groups",
    "palettes"
  ],
  "properties": {
    "scene": {
      "$ref": "#/$defs/scene"
    },
    "groups": {
      "type": "object",
      "additionalProperties": {
        "type": "object",
        "additionalProperties": false,
        "properties": {
          "name": {
            "type": "string",
            "minLength": 1,
            "maxLength": 80
          },
          "zones": {
            "type": "array",
            "items": {
              "enum": [
                "A1",
                "A2",
                "A3",
                "A4",
                "B1",
                "B2",
                "B3",
                "B4"
              ]
            },
            "minItems": 1,
            "maxItems": 512,
            "uniqueItems": true
          }
        },
        "required": [
          "name",
          "zones"
        ]
      },
      "maxProperties": 64,
      "propertyNames": {
        "pattern": "^[A-Za-z0-9_-]{1,64}$"
      }
    },
    "palettes": {
      "type": "object",
      "additionalProperties": {
        "type": "object",
        "additionalProperties": false,
        "properties": {
          "name": {
            "type": "string",
            "minLength": 1,
            "maxLength": 80
          },
          "colors": {
            "type": "array",
            "items": {
              "type": "array",
              "items": {
                "type": "integer",
                "minimum": 0,
                "maximum": 255
              },
              "minItems": 4,
              "maxItems": 4
            },
            "minItems": 1,
            "maxItems": 6
          }
        },
        "required": [
          "name",
          "colors"
        ]
      },
      "maxProperties": 64,
      "propertyNames": {
        "pattern": "^[A-Za-z0-9_-]{1,64}$"
      }
    }
  },
  "$defs": {
    "scene": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "id": {
          "type": "string",
          "pattern": "^[A-Za-z0-9_-]{1,64}$"
        },
        "name": {
          "type": "string",
          "minLength": 1,
          "maxLength": 80
        },
        "description": {
          "type": "string",
          "maxLength": 400
        },
        "category": {
          "type": "string",
          "minLength": 1,
          "maxLength": 80
        },
        "colors": {
          "type": "array",
          "items": {
            "type": "array",
            "items": {
              "type": "integer",
              "minimum": 0,
              "maximum": 255
            },
            "minItems": 4,
            "maxItems": 4
          },
          "minItems": 1,
          "maxItems": 6
        },
        "bpm": {
          "anyOf": [
            {
              "type": "number",
              "minimum": 20,
              "maximum": 300
            },
            {
              "type": "null"
            }
          ]
        },
        "version": {
          "const": 2
        },
        "tags": {
          "type": "array",
          "items": {
            "type": "string",
            "maxLength": 40
          },
          "minItems": 0,
          "maxItems": 20
        },
        "favorite": {
          "type": "boolean"
        },
        "created": {
          "type": "string",
          "minLength": 1,
          "maxLength": 80
        },
        "modified": {
          "type": "string",
          "minLength": 1,
          "maxLength": 80
        },
        "gain": {
          "type": "number",
          "minimum": 0,
          "maximum": 1
        },
        "energy": {
          "type": "number",
          "minimum": 0,
          "maximum": 1
        },
        "sensitivity": {
          "type": "number",
          "minimum": 0,
          "maximum": 1
        },
        "transition": {
          "enum": [
            "linear",
            "smooth",
            "direct"
          ]
        },
        "fade": {
          "type": "integer",
          "minimum": 0,
          "maximum": 60000
        },
        "meter": {
          "type": "integer",
          "minimum": 1,
          "maximum": 16
        },
        "unit": {
          "enum": [
            "seconds",
            "beats",
            "bars",
            "hits"
          ]
        },
        "interval": {
          "type": "number",
          "minimum": 1,
          "maximum": 3600
        },
        "fallback": {
          "type": "number",
          "minimum": 1,
          "maximum": 3600
        },
        "base": {
          "$ref": "#/$defs/layer"
        },
        "effects": {
          "type": "array",
          "items": {
            "$ref": "#/$defs/layer"
          },
          "minItems": 0,
          "maxItems": 24
        }
      },
      "required": [
        "id",
        "name",
        "description",
        "category",
        "colors",
        "bpm",
        "version",
        "tags",
        "favorite",
        "created",
        "modified",
        "gain",
        "energy",
        "sensitivity",
        "transition",
        "fade",
        "meter",
        "unit",
        "interval",
        "fallback",
        "base",
        "effects"
      ]
    },
    "layer": {
      "type": "object",
      "additionalProperties": false,
      "properties": {
        "enabled": {
          "type": "boolean"
        },
        "trigger": {
          "enum": [
            "periodic",
            "midi",
            "manual"
          ]
        },
        "kind": {
          "enum": [
            "fixed",
            "fade",
            "breathe",
            "pulse",
            "alternate",
            "sweep",
            "chase",
            "change",
            "accent",
            "transition",
            "variation",
            "random",
            "blackout"
          ]
        },
        "targets": {
          "type": "array",
          "items": {
            "type": "string",
            "pattern": "^[A-Za-z0-9_-]{1,64}$"
          },
          "minItems": 1,
          "maxItems": 512,
          "uniqueItems": true
        },
        "palette": {
          "type": "string"
        },
        "distribution": {
          "enum": [
            "uniform",
            "alternate",
            "sequence",
            "mirror",
            "group",
            "gradient",
            "random"
          ]
        },
        "low": {
          "type": "number",
          "minimum": 0,
          "maximum": 1
        },
        "high": {
          "type": "number",
          "minimum": 0,
          "maximum": 1
        },
        "priority": {
          "type": "integer",
          "minimum": 0,
          "maximum": 90
        },
        "property": {
          "enum": [
            "color",
            "gain",
            "both"
          ]
        },
        "period": {
          "type": "number",
          "minimum": 1,
          "maximum": 3600
        },
        "duration": {
          "type": "integer",
          "minimum": 300,
          "maximum": 60000
        },
        "attack": {
          "type": "integer",
          "minimum": 0,
          "maximum": 60000
        },
        "release": {
          "type": "integer",
          "minimum": 100,
          "maximum": 60000
        },
        "cooldown": {
          "type": "integer",
          "minimum": 250,
          "maximum": 60000
        },
        "chance": {
          "type": "number",
          "minimum": 0,
          "maximum": 1
        },
        "event": {
          "enum": [
            "note_on",
            "note_off",
            "control_change",
            "poly_aftertouch",
            "channel_aftertouch"
          ]
        },
        "zone": {
          "type": "string"
        },
        "channel": {
          "anyOf": [
            {
              "type": "integer",
              "minimum": 1,
              "maximum": 16
            },
            {
              "type": "null"
            }
          ]
        },
        "note": {
          "anyOf": [
            {
              "type": "integer",
              "minimum": 0,
              "maximum": 127
            },
            {
              "type": "null"
            }
          ]
        },
        "minimum": {
          "type": "integer",
          "minimum": 0,
          "maximum": 127
        },
        "maximum": {
          "type": "integer",
          "minimum": 0,
          "maximum": 127
        },
        "curve": {
          "enum": [
            "linear",
            "progressive",
            "degressive",
            "threshold",
            "fixed"
          ]
        }
      },
      "required": [
        "enabled",
        "trigger",
        "kind",
        "targets",
        "palette",
        "distribution",
        "low",
        "high",
        "priority",
        "property",
        "period",
        "duration",
        "attack",
        "release",
        "cooldown",
        "chance",
        "event",
        "zone",
        "channel",
        "note",
        "minimum",
        "maximum",
        "curve"
      ]
    }
  }
}

## examples/static.json

{
  "scene": {
    "version": 2,
    "id": "demo-static",
    "name": "Démo ambre violet",
    "description": "",
    "category": "Pop",
    "tags": [],
    "favorite": false,
    "created": "2026-01-01T00:00:00Z",
    "modified": "2026-01-01T00:00:00Z",
    "gain": 0.35,
    "energy": 0.5,
    "sensitivity": 0.5,
    "transition": "smooth",
    "fade": 1200,
    "bpm": null,
    "meter": 4,
    "unit": "seconds",
    "interval": 5,
    "fallback": 5,
    "colors": [
      [
        255,
        105,
        30,
        0
      ],
      [
        120,
        45,
        205,
        0
      ]
    ],
    "base": {
      "enabled": true,
      "trigger": "periodic",
      "kind": "fixed",
      "targets": [
        "tous"
      ],
      "palette": "",
      "distribution": "alternate",
      "low": 0.6,
      "high": 0.6,
      "priority": 10,
      "property": "both",
      "period": 4,
      "duration": 800,
      "attack": 100,
      "release": 500,
      "cooldown": 300,
      "chance": 1,
      "event": "note_on",
      "zone": "",
      "channel": null,
      "note": null,
      "minimum": 1,
      "maximum": 127,
      "curve": "linear"
    },
    "effects": []
  },
  "groups": {
    "tous": {
      "name": "tous",
      "zones": [
        "A1",
        "A2",
        "A3",
        "A4",
        "B1",
        "B2",
        "B3",
        "B4"
      ]
    }
  },
  "palettes": {}
}

## examples/reactive-drums.json

{
  "scene": {
    "version": 2,
    "id": "demo-kick",
    "name": "Démo kick",
    "description": "",
    "category": "Pop",
    "tags": [],
    "favorite": false,
    "created": "2026-01-01T00:00:00Z",
    "modified": "2026-01-01T00:00:00Z",
    "gain": 0.35,
    "energy": 0.5,
    "sensitivity": 0.5,
    "transition": "smooth",
    "fade": 1200,
    "bpm": null,
    "meter": 4,
    "unit": "seconds",
    "interval": 5,
    "fallback": 5,
    "colors": [
      [
        255,
        105,
        30,
        0
      ],
      [
        120,
        45,
        205,
        0
      ]
    ],
    "base": {
      "enabled": true,
      "trigger": "periodic",
      "kind": "fixed",
      "targets": [
        "tous"
      ],
      "palette": "",
      "distribution": "alternate",
      "low": 0.6,
      "high": 0.6,
      "priority": 10,
      "property": "both",
      "period": 4,
      "duration": 800,
      "attack": 100,
      "release": 500,
      "cooldown": 300,
      "chance": 1,
      "event": "note_on",
      "zone": "",
      "channel": null,
      "note": null,
      "minimum": 1,
      "maximum": 127,
      "curve": "linear"
    },
    "effects": [
      {
        "enabled": true,
        "trigger": "midi",
        "kind": "accent",
        "targets": [
          "tous"
        ],
        "palette": "",
        "distribution": "uniform",
        "low": 0,
        "high": 0.75,
        "priority": 70,
        "property": "both",
        "period": 4,
        "duration": 350,
        "attack": 0,
        "release": 300,
        "cooldown": 300,
        "chance": 1,
        "event": "note_on",
        "zone": "kick",
        "channel": null,
        "note": null,
        "minimum": 45,
        "maximum": 127,
        "curve": "linear"
      }
    ]
  },
  "groups": {
    "tous": {
      "name": "tous",
      "zones": [
        "A1",
        "A2",
        "A3",
        "A4",
        "B1",
        "B2",
        "B3",
        "B4"
      ]
    }
  },
  "palettes": {}
}
