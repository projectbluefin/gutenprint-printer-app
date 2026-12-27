# Gutenprint Printer Application

## INTRODUCTION

This repository contains a Printer Application for printing with the
Gutenprint printer driver. This allows high-quality printing on a wide
range of inkjet, lasre, and dye-sublimation printers, especially
inkjets from Epson and Canon, PCL laser printers (both monochrome and
color), and dye-sublimation photo printers. This driver is especially
recommended for photos and fine-art printing. It is also an
alternative to the [Ghostscript Printer
Application](https://github.com/OpenPrinting/ghostscript-printer-app)
for PCL 4/5c/e laser printers.

It uses [PAPPL](https://www.msweet.org/pappl) to support IPP printing
from multiple operating systems. In addition, it uses the resources of
[cups-filters 2.x](https://github.com/OpenPrinting/cups-filters)
(filter functions in libcupsfilters, libppd) and
[pappl-retrofit](https://github.com/OpenPrinting/pappl-retrofit)
(encapsulating classic CUPS drivers in Printer Applications). The code
of pappl-retrofit is derived from the
[hp-printer-app](https://github.com/michaelrsweet/hp-printer-app).

The printer driver itself and the software to communicate with the
printer hardware is taken from the [Gutenprint
project](http://gimp-print.sourceforge.net/), also the Information
about supported printer models and their capabilities.

Your contributions are welcome. Please post [issues and pull
requests](https://github.com/projectbluefin/gutenprint-printer-app/issues) in
this repository. See [how issues and PRs work
here](https://github.com/projectbluefin/common/blob/main/docs/skills/label-workflow.md)
for what happens after an issue or pull request is opened.

**Note: Gutenprint is an actively maintained project, therefore it
would also be the correct way if Gutenprint gets turned into a Printer
Application by its maintainers, or at least this be offered as an
alternative to the classic CUPS driver. Especially they should create
a native Printer Application, meaning that it does not use PPDs, CUPS
filters, and CUPS backends internally. As soon as the Gutenprint
project provides a native Printer Application, this Printer
Application retro-fitting the CUPS driver will get discontinued.**

Please check whether your printer is a driverless IPP printer
(AirPrint, Mopria, IPP Everywhere, Wi-Fi Direct Print, prints from
phones) as in this case you do not need any Printer Application at
all. Most modern printers, even the cheapest models, are driverless
IPP printers. Even USB-only printers can be driverless IPP, and you
can generally use driverless IPP via USB, try
[ipp-usb](https://github.com/OpenPrinting/ipp-usb) for these cases
first.


### Supported printers

The FSDK OCI image declares **3,609 printer model names** across 54 manufacturers through Gutenprint 5.3.6's English expert PPD generator.
This represents driver-declared printing support, not a claim that every model has been tested with physical hardware. It does not imply scanning support.

The complete searchable list of models is documented in [**SUPPORTED-PRINTERS.md**](SUPPORTED-PRINTERS.md).

#### Table of Contents by Manufacturer

- [Apollo](SUPPORTED-PRINTERS.md#apollo)
- [Apple](SUPPORTED-PRINTERS.md#apple)
- [Brother](SUPPORTED-PRINTERS.md#brother)
- [Canon](SUPPORTED-PRINTERS.md#canon)
- [CIAAT](SUPPORTED-PRINTERS.md#ciaat)
- [Citizen](SUPPORTED-PRINTERS.md#citizen)
- [Compaq](SUPPORTED-PRINTERS.md#compaq)
- [Dai Nippon Printing](SUPPORTED-PRINTERS.md#dai-nippon-printing)
- [DatamaxONeil](SUPPORTED-PRINTERS.md#datamaxoneil)
- [DEC](SUPPORTED-PRINTERS.md#dec)
- [Dell](SUPPORTED-PRINTERS.md#dell)
- [Epson](SUPPORTED-PRINTERS.md#epson)
- [Fujifilm](SUPPORTED-PRINTERS.md#fujifilm)
- [Fujitsu](SUPPORTED-PRINTERS.md#fujitsu)
- [Generic](SUPPORTED-PRINTERS.md#generic)
- [Gestetner](SUPPORTED-PRINTERS.md#gestetner)
- [HiTi](SUPPORTED-PRINTERS.md#hiti)
- [Honeywell](SUPPORTED-PRINTERS.md#honeywell)
- [HP](SUPPORTED-PRINTERS.md#hp)
- [IBM](SUPPORTED-PRINTERS.md#ibm)
- [Infotec](SUPPORTED-PRINTERS.md#infotec)
- [Joyspace](SUPPORTED-PRINTERS.md#joyspace)
- [Kodak](SUPPORTED-PRINTERS.md#kodak)
- [Kyocera](SUPPORTED-PRINTERS.md#kyocera)
- [Lanier](SUPPORTED-PRINTERS.md#lanier)
- [Lexmark](SUPPORTED-PRINTERS.md#lexmark)
- [Magicard](SUPPORTED-PRINTERS.md#magicard)
- [Minolta](SUPPORTED-PRINTERS.md#minolta)
- [Mitsubishi](SUPPORTED-PRINTERS.md#mitsubishi)
- [NEC](SUPPORTED-PRINTERS.md#nec)
- [Nidac Copal](SUPPORTED-PRINTERS.md#nidac-copal)
- [NRG](SUPPORTED-PRINTERS.md#nrg)
- [Oki](SUPPORTED-PRINTERS.md#oki)
- [Olivetti](SUPPORTED-PRINTERS.md#olivetti)
- [Olmec](SUPPORTED-PRINTERS.md#olmec)
- [Olympus](SUPPORTED-PRINTERS.md#olympus)
- [Panasonic](SUPPORTED-PRINTERS.md#panasonic)
- [PCPI](SUPPORTED-PRINTERS.md#pcpi)
- [Raven](SUPPORTED-PRINTERS.md#raven)
- [Ricoh](SUPPORTED-PRINTERS.md#ricoh)
- [Samsung](SUPPORTED-PRINTERS.md#samsung)
- [Savin](SUPPORTED-PRINTERS.md#savin)
- [Seiko](SUPPORTED-PRINTERS.md#seiko)
- [Sharp](SUPPORTED-PRINTERS.md#sharp)
- [Shinko](SUPPORTED-PRINTERS.md#shinko)
- [Sinfonia](SUPPORTED-PRINTERS.md#sinfonia)
- [Sony](SUPPORTED-PRINTERS.md#sony)
- [Star](SUPPORTED-PRINTERS.md#star)
- [Stryker](SUPPORTED-PRINTERS.md#stryker)
- [Swiftfoto](SUPPORTED-PRINTERS.md#swiftfoto)
- [Tally](SUPPORTED-PRINTERS.md#tally)
- [Tektronix](SUPPORTED-PRINTERS.md#tektronix)
- [Toshiba](SUPPORTED-PRINTERS.md#toshiba)
- [Xerox](SUPPORTED-PRINTERS.md#xerox)

### Properties

- A Printer Application providing the Gutenprint CUPS Raster printer
  driver and all printer's PPDs of Gutenprint. This allows easy
  printing in high quality, including photos on photo paper. The
  specialized CUPSbackend for dye sublimation printers with
  proprietary USB communication protocols is also included.

- The Printer Application checks the supported number of
  vendor-specific options/attributes of the installed PAPPL library,
  `PAPPL_MAX_VENDOR` and uses the expert PPDs only if 256 or more
  vendor-specific options are supported, otherwise the simplified PPDs
  are used. By default, the number is 32 and in the Snap we modify it
  to be 256, meaning that the Gutenprint Printer Application Snap in
  the Snap Store uses expert PPDs, while a quick build with `make`,
  using an installed standard PAPPL library uses the simplified PPD
  files.

- Available printer devices are discovered (and used) with CUPS'
  backends and with Gutenprint's dye-sublimation printer backend in
  addition and not with PAPPL's own backends. This way dye-sublimation
  printers are discovered with the correct backend for their totally
  proprietary communication protocol. Also quirk workarounds for USB
  printers with compatibility problems are used (and are editable) and
  Gutenprint output can get send to the printer via IPP, IPPS
  (encrypted!), and LPD in addition to socket (usually port 9100). The
  SNMP backend can get configured (community, address scope).

- If you have an unusual system configuration or a personal firewall
  your printer will perhaps not get discovered. In this situation the
  fully manual "Network Printer" entry in combination with the
  hostname/IP field can be helpful.

- PWG Raster, Apple Raster or image input data does not get converted
  to PostScript or PDF, it is only converted/scaled to the required
  color space and resolution and then fed into the Gutenprint CUPS
  Raster driver.

- PDF and PostScript input data is rendered into raster data using
  Ghostscript.

- The information about which printer models are supported and which
  are their capabilities is based on the PPD files which get
  auto-generated by Gutenprint when using it with CUPS. The PPD
  generator is included in the Snap.

- Standard job IPP attributes are mapped to the driver's option
  settings best fitting to them so that users can print from any type
  of client (like for example a phone or IoT device) which only
  supports standard IPP attributes and cannot retrive the PPD
  options. Trays, media sizes, media types, and duplex can get mapped
  easily, but when it comes to color and quality it gets more complex,
  as relevant options differ a lot in the PPD files. Here we use an
  algorithm which automatically (who wants hand-edit ~3000 PPD files
  for the assignments) finds the right set of option settings for each
  combination of `print-color-mode` (`color`/`monochrome`),
  `print-quality` (`draft`/`normal`/`high`), and
  `print-content-optimize`
  (`auto`/`photo`/`graphics`/`text`/`text-and-graphics`) in the PPD of
  the current printer. So you have easy access to the full quality or
  speed of your printer without needing to deal with printer-specific
  option settings (the original options are still accessible via web
  admin interface).

### To Do

- PDF test page, for example generated with the bannertopdf filter, or
  perhaps even a Raster test page.

- Human-readable strings for vendor options (Needs support by PAPPL:
  [Issue #58: Localization
  support](https://github.com/michaelrsweet/pappl/issues/58))

- Internationalization/Localization (Needs support by PAPPL: [Issue
  #58: Localization
  support](https://github.com/michaelrsweet/pappl/issues/58))

- SNMP Ink level check via ps_status() function (Needs support by PAPPL:
  [Issue #83: CUPS does IPP and SNMP ink level polls via backends,
  PAPPL should have functions for
  this](https://github.com/michaelrsweet/pappl/issues/83))


## THE SNAP

### Installing and building

To just run and use this Printer Application, simply install it from
the Snap Store:

```
sudo snap install --edge gutenprint-printer-app
```

Then follow the instructions below for setting it up.

To build the Snap by yourself, in the main directory of this
repository run

```
snapcraft snap
```

This will download all needed packages and build the Gutenprint
Printer Application. Note that PAPPL and cups-filters (upcoming 2.0)
are pulled directly from their GIT repositories, as there are no
appropriate releases yet. This can also lead to the fact that this
Printer Application will suddenly not build any more.

To install the resulting Snap run

```
sudo snap install --dangerous gutenprint-printer-app_1.0_amd64.snap
```


### Setting up

The Printer Application will automatically be started as a server daemon.

Enter the web interface

```
http://localhost:8000/
```

Use the web interface to add a printer. Supply a name, select the
discovered printer, then select make and model. Also set the installed
accessories, loaded media and the option defaults. Accessory
configuration and option defaults can also offen get polled from the
printer.

Then print PDF, PostScript, JPEG, Apple Raster, or PWG Raster files
with

```
gutenprint-printer-app FILE
```

or print with CUPS, CUPS (and also cups-browsed) discover and treat
the printers set up with this Printer Application as driverless IPP
printers (IPP Everywhere and AirPrint).

See

```
gutenprint-printer-app --help
```

for more options.

Use the "-o log-level=debug" argument for verbose logging in your
terminal window.

You can add files to `/var/snap/gutenprint-printer-app/common/usb/`
for additional USB quirk rules. Edit the existing files only for quick
tests, as they get replaced at every update of the Snap (to introduce
new rules).

You can edit the
`/var/snap/gutenprint-printer-app/common/cups/snmp.conf` file for
configuring SNMP network printer discovery.

## FSDK OCI Printer Application

This repository's BuildStream OCI image is built from the Gutenprint source
pinned in `include/source-pins.yml` on the shared printing base
`printing/base.bst` from `projectbluefin/fsdk-containers`, junctioned at a
pinned commit in `elements/fsdk-containers.bst`. The base is the **only CUPS
owner**: it supplies the patched FSDK CUPS, libcupsfilters, cups-filters,
libppd, Ghostscript, mutool and nonroot avahi-daemon, plus the PAPPL build
with `PAPPL_MAX_VENDOR=256` and the `cups:socket` manual network-printer web
form, and pappl-retrofit. FSDK itself is reached only through that junction
(`fsdk-containers.bst:freedesktop-sdk.bst:...`). Gutenprint contributes the
real raster filter, dye-sublimation USB backend, PPD generator, expert and
simplified PPDs, and `escputil`. The shipped application selects expert PPDs.
The final image is composed from runtime domains only and uses the shared
printing cleanup recipe. Bash, Python, and ordinary Python bytecode remain for
the application and its drivers. `just verify` checks both the shared and
application-specific forbidden paths as well as development files such as
headers, static archives, pkg-config and CMake files.

CI seeds the base from the cosign-verified
`ghcr.io/projectbluefin/printing-base-devel:<arch>-<key>` BuildStream bundle
before building, and builds it locally when no verified bundle exists.
Renovate tracks fsdk-containers `main` and bumps the junction ref against
`main`; those pull requests merge themselves once the required native image
checks pass, and reverting one is the rollback. The publish workflow stamps the
`io.projectbluefin.fsdk.version` and `io.projectbluefin.fsdk.ref` image labels
from the FSDK release that the junctioned commit builds on
(`scripts/fsdk-pin.sh`). A bare ref bump is complete, even when
fsdk-containers' own FSDK release changes: fsdk-containers keeps
`include/fsdk-version.yml` gitignored, and `oci/printing-runtime-layer.bst`
expands `%{fsdk-version}` into its image labels, so the value is part of the
shared runtime layer's cache key. `just bst` and `just sbom` therefore
regenerate the gitignored
`junction-files/fsdk-containers/include/fsdk-version.yml` from the pinned
fsdk-containers commit (`scripts/stage-fsdk-version.sh`) before every
BuildStream call.

The image's first layer is fsdk-containers' shared printing runtime layer
(`ghcr.io/projectbluefin/printing-runtime-layer`), so a host that runs several
printer families pinned to the same fsdk-containers ref downloads that
software once. `just build` runs `just prepare-parent`
(`scripts/fetch-runtime-parent.sh`): it resolves the `<arch>-<full-key>` tag of
`fsdk-containers.bst:oci/printing-runtime-layer.bst`, verifies that digest with
cosign against fsdk-containers' `printing-runtime-layer.yml` on `main`, and
copies the same digest into `runtime-parent/` as the OCI parent. A junction
bump can reach the merge queue before fsdk-containers has published the layer
for the new ref, so the script polls for the tag for up to 30 minutes
(`RUNTIME_PARENT_WAIT` and `RUNTIME_PARENT_POLL`, in seconds, override the
limit and the interval) before it fails. This needs
`cosign`, `skopeo` and `jq` on the host. The OCI element still takes the full
final rootfs as its layer; `build-oci` (in `gzip` mode) copies the parent layer
byte for byte and stores only the differences above it. `just verify` checks
that layer 0 of the built image has the parent's digest
(`just check-shared-layer`).

The source build explicitly stages GLib's `glib-mkenums` and Python for
`autogen.sh`; CUPS PPD generators install into `/usr/bin` because FSDK owns
`/usr/sbin` as a symlink. On first boot, the app copies the shared CUPS and
Gutenprint USB quirks into its persistent state without overwriting edits.

The application source is Apache-2.0; bundled Gutenprint drivers are
GPL-2.0-or-later. Release metadata records both, while the signed SPDX SBOM
provides the complete transitive license inventory.

Install `just`, Podman, FUSE 3, cosign, skopeo and jq. Build and exercise the native image with:

```sh
just validate
just verify
```

`just validate` runs the Python unit tests in `tests/`; the install-pin gate
(`tests/test_python_install_pins.py`) needs PyYAML
(`pip install -r .github/requirements-ci.txt`).

`just verify` builds the OCI image, checks the nonroot HTTP/HTTPS appliance,
and prints a real IPP test page through the Gutenprint ESC/P2 raster filter
and CUPS socket backend into a byte-capturing sink. No local printer is
required. It also checks that the configured queue survives restart, that
two instances coexist on one host (`tests/coexistence.sh`, below), and that
the image ships none of Avahi's sample remote-login records
(`just check-no-remote-login-records`, below).
The local image is tagged `ghcr.io/projectbluefin/gutenprint-printer-app:build`
for main only. CI on pull requests runs `just validate`: the unit tests,
the source-pin agreement check, the host-only entrypoint rejections
(`tests/entrypoint-validation.sh`), the host-only entrypoint launch and
supervision checks (`tests/entrypoint-supervisor.sh`) and the BuildStream graph. The merge
queue and manual `workflow_dispatch` runs build the image and run
`just verify` on native x86_64 and aarch64 without registry write credentials.

Full builds restore BuildStream's local cache (`~/.cache/buildstream/{cas,artifacts,source_protos}`)
from the Actions cache, one entry per arch. Only `.github/workflows/bst-cache.yml` saves it: on
pushes to `main` that touch BuildStream inputs, nightly, and on demand. It builds with
`ci/buildstream.conf` (saved only when an arch fits in 9000 MB uncompressed; a larger cache skips the save with a warning, and the job still succeeds) and prunes older entries. To reset, run `gh cache delete --all`.
Every CI `bst` call runs with `BST_FLAGS=--config /src/ci/buildstream.conf`,
which the `just bst` recipe passes through. That config fetches sources only
from the Bluefin source cache.
It also lists GitHub's GNOME mirror for the `gnome-build-meta` junction, which
BuildStream tries before gitlab.gnome.org. `just sbom` mounts the same file as
the container's default BuildStream config, because `buildstream-sbom` takes
no `--config` option.

Only the organization Renovate runner updates the Gutenprint OCI source:
`renovate.json` proposes an atomic tag, dereferenced Git commit and matching
package revision in `include/source-pins.yml` against `main`. Those
proposals are never auto-merged. Upstream's separate Snap/Rockcraft source
updater does not own these BuildStream pins.

Renovate owns every pin: `include/source-pins.yml`, the fsdk-containers
junction in `elements/fsdk-containers.bst` and GitHub Actions digests.
`tests/source-pins.sh`, run by `just validate` on every pull request, fails a
proposal whose refs and version metadata disagree: the packaged version must
carry the Debian revision of the pinned tag, the tag must dereference to the
pinned commit on Salsa, and the junctioned fsdk-containers commit must name its
FSDK release. `tests/image-metadata.sh`, run by `just verify`, then checks that
the built image's labels carry those same values.

Every push to `main` publishes: `.github/workflows/registry-actions.yml`
builds and runs `just verify` on native x86_64 and aarch64, then pushes a
multiarchitecture index with a signed image, signed SPDX SBOM, and GitHub
provenance attestation. It pushes, signs (index and both architecture
manifests), attests and verifies everything by digest, and creates tags only
after every check passes, so a failed publish leaves no tagged, unsigned
image. It stamps the release labels into the built OCI layout's configuration
with `umoci` and pushes that layout with `skopeo copy --preserve-digests`,
never through container storage, which may recompress the shared layer 0. Tags:

- `ghcr.io/projectbluefin/gutenprint-printer-app:<gutenprint-version>` (for
  example `5.3.6-4.3`) and `:stable` move to every verified `main` commit;
  ChairLift consumes `:stable` with Podman `AutoUpdate=registry`.
  `<gutenprint-version>-x86_64` and `-aarch64` move with them.
- `:sha-<main commit>` is immutable; the workflow refuses to overwrite it.

There is no `latest` or `edge` tag. Pin the `sha-` tag or the `sha256:` index
digest when deploying without auto-update.

The OCI process runs as UID/GID `65532:65532`. For rootless Podman,
prepare its dedicated state directory and run on an unused port:

```sh
mkdir -p .state/gutenprint
podman unshare chown -R 65532:65532 .state/gutenprint
podman run --rm --name gutenprint-printer-app \
  --network host -e PORT=18050 \
  -v "$PWD/.state/gutenprint:/var/lib/gutenprint-printer-app:Z" \
  ghcr.io/projectbluefin/gutenprint-printer-app:build
```

Open `http://127.0.0.1:18050/`; the IPP endpoint also serves HTTPS. Avahi
advertises Gutenprint printers under their app-specific service identity;
the state, SNMP configuration, USB quirks and PPDs stay in **this app's**
volume. To run alongside other Printer Applications, assign each a different
port and state directory, and never mount one state directory into two
running applications. Admins should assign each physical printer to one
application only: the same USB device must not be presented to multiple
instances, and each queue's DNS-SD name must be unique on the LAN. Each
instance runs its own D-Bus and Avahi inside the container; do not mount the
host D-Bus socket or share Avahi runtime directories between instances.

The shared, noncritical countme reporter sends an anonymous HTTPS `PUT` to
`https://countme.projectbluefin.io/v1/ping` with only
`{"image":"gutenprint-printer-app/main:unknown"}`. This measures an active
reporting app installation per UTC calendar day, not unique hosts, physical
printers, or print jobs. A successful report records the UTC day in the state
volume so a restart that day does not report again. Keep the same state when
disabling and re-enabling an instance in ChairLift. The stream is `unknown`
because an image digest does not identify its release tag; reporting failure
does not stop printing.

`tests/coexistence.sh` proves this isolation against the real image without
hardware: it starts two instances on adjacent ports with separate volumes,
creates a different synthetic Gutenprint queue in each through the web
admin form, prints from both into separate socket sinks, and browses the
link's mDNS traffic with `tests/mdns-browse.py` (a dependency-free resolver
that observes what any other LAN host sees). Each `_ipp._tcp` and
`_ipps._tcp` service must belong to exactly one instance and resolve to that
instance's port and `rp=` path; both instances are then recreated on their
volumes and must still expose only their own queue and advertisement. If two
instances do publish the same queue name, PAPPL keeps both reachable but
renames the later advertisement with a suffix such as `name (9479AE)`; the
test fails on that, so give every queue a unique name rather than relying on
the rename. Run it against another build with
`IMAGE=<ref> PORT=<base-port> tests/coexistence.sh`.

This appliance serves neither SSH nor SFTP, so advertising `_ssh._tcp` or
`_sftp-ssh._tcp` under the host's name would misdirect LAN users. The image
therefore ships none of Avahi's sample remote-login records:
`just check-no-remote-login-records` (run by `just verify`) asserts the built
image carries no `/etc/avahi/services/{ssh,sftp-ssh}.service`. It needs only
Podman, so a reintroduction fails `just verify` without host networking.

`just verify-service-advertisements` is the host-network counterpart. On an
otherwise quiet test LAN it browses the real records before and after
starting two instances and restarting one of them with distinct names, ports and state
volumes, proving neither adds a remote-login record while each instance's own
IPP queue still resolves on its distinct port. It needs host Avahi and
`avahi-browse`, so it is an operator-run recipe rather than part of
`just verify`, and it claims nothing about physical discovery or printed
paper. `tests/service-advertisements.sh` accepts `IMAGE=<ref>` to observe
another build, `PORT=<base-port>` to move the two instances off the default
`18546`/`18547`, and `EVIDENCE_DIR=<dir>` to keep the browsed records,
container logs and image metadata instead of a temporary directory.

The state is private to the app's user. On every start the entrypoint
applies `umask 077`, so the state file, log, spooled jobs and TLS keys are
created `0600`. It also resets the `spool` and `cups/ssl` directories to
`0700`, along with the state directory itself when UID 65532 owns it, as in
the `podman unshare chown` step above. A volume hides the image's directory
modes, which is why they are reapplied. Existing file contents and modes are
not changed, and nothing is migrated. Startup fails if a private directory
cannot be created or secured, or if the state directory, `cups`, `spool` or
`cups/ssl` is a symlink.
Read the volume from the host with `podman unshare`.

### Web interface and access control

PAPPL serves IPP and the web interface on the same port, and the appliance runs
on host networking. Printing over IPP and the DNS-SD advertisement are open to
the network: any client that can reach the printer can print on it and sees it
advertised. The administrative pages are not. PAPPL answers a request for an
administrative or log page only when it arrives from the machine the appliance
runs on, over the loopback address; the same request from any other machine
answers `403 Forbidden`, with or without a credential. A request that arrives
from the network but names the loopback address in its `Host:` header is
refused even earlier, with `400 Bad Request`. The status page at `/`
stays readable from the network, without the administrative controls. The
entrypoint prints a `NOTICE` about this at startup.

Turning the web interface off entirely is one environment variable away; every
value is validated, and a value the appliance cannot honour stops the container
instead of starting it with a setting the server would ignore (exit `64` for a
malformed value, `78` for a value this image cannot enforce):

| Variable | Forwarded as | Accepted values |
| --- | --- | --- |
| `PRINTER_APP_SERVER_OPTIONS` | `-o server-options=…` | Comma-separated PAPPL server options from the allow-list: `no-web-interface`. |
| `PRINTER_APP_AUTH_SERVICE` | `-o auth-service=…` | A PAM service name; refused (exit `78`) while the base builds PAPPL without PAM. |
| `PRINTER_APP_ADMIN_GROUP` | `-o admin-group=…` | A group from the image's `/etc/group`; requires `PRINTER_APP_AUTH_SERVICE`. |
| `PRINTER_APP_LISTEN_HOSTNAME` | `-o listen-hostname=localhost` | Only `localhost`: binds the listener to loopback for host-network runs, limiting IPP and web access to the host; any other non-empty value exits `64`. Unset leaves the listener unrestricted. |

`PRINTER_APP_SERVER_OPTIONS=no-web-interface` turns the web interface off
entirely: every web page, including the per-printer configuration,
pappl-retrofit's "Device Settings" pages and the `/logs` and `/logfile.txt` log
views, answers `404`, while IPP printing, IPP administration from the container
itself, and DNS-SD advertisement keep working. Manage printers with the
command-line client from inside the container (`podman exec gutenprint-printer-app gutenprint-printer-app -u ipp://127.0.0.1:18050/ipp/system … add`):

```sh
mkdir -p .state/gutenprint
podman unshare chown -R 65532:65532 .state/gutenprint
podman run --rm --name gutenprint-printer-app \
  --network host -e PORT=18050 \
  -e PRINTER_APP_SERVER_OPTIONS=no-web-interface \
  -v "$PWD/.state/gutenprint:/var/lib/gutenprint-printer-app:Z" \
  ghcr.io/projectbluefin/gutenprint-printer-app:build
```

`PRINTER_APP_AUTH_SERVICE` and `PRINTER_APP_ADMIN_GROUP` are accepted so the
configuration surface is stable for supervisors such as ChairLift, but the
shared printing base builds PAPPL with `--disable-libpam`, so
`PRINTER_APP_AUTH_SERVICE` is refused outright with exit `78` and a diagnostic
naming `no-web-interface` as the alternative. Forwarding the option regardless
would not authenticate anyone: PAPPL would answer every administration request
with `401`. Administering the appliance from another machine needs a
PAM-enabled PAPPL and the `web-remote` server option, and this image offers
neither; until the base ships PAM, the loopback-only behaviour above is the
boundary.

Setting an unlisted server option such as `no-tls`, `none` or `web-remote`, a
name with characters outside `[A-Za-z0-9_.-]`, a group PAPPL cannot resolve (it
would otherwise skip the group check and admit every authenticated user), or a
group without an auth service is rejected, as is a `PRINTER_APP_LISTEN_HOSTNAME`
other than `localhost`. `tests/entrypoint-validation.sh` covers those
rejections and the `listen-hostname` forwarding on the host (pull requests run
it via `just validate`);
`tests/appliance.sh` verifies the `no-web-interface` behaviour, the
loopback-only administration and the `PRINTER_APP_LISTEN_HOSTNAME=localhost`
listener against the built image.

Keep USB absent for LAN-only instances. For a USB printer, pass only the
assigned device node to the rootless Podman command, for example
`--device /dev/bus/usb/001/004 --group-add keep-groups` (find the node with
`lsusb`; the runtime must preserve supplementary groups, as crun does). The
host user must already have read/write access to that node through a host
udev rule or device group: container flags cannot grant access the host
user lacks, and SELinux device policy may also need host administrator
configuration. Do not pass all of `/dev/bus/usb`, use `--privileged` to
conceal an access failure, or give two Printer Applications the same node.
Stop conflicting host CUPS queues or other owners of the device first; an
IPP-over-USB printer is normally owned by `ipp-usb`, and clients should use
its IPP service instead of claiming the USB interface again. USB bus and
device numbers change on reconnect, so resolve the printer's serial to its
current node and recreate the container. Nothing here implements hotplug
assignment or a cross-application ownership lock: device ownership is an
explicit deployment decision.

Real USB access, physical LAN discovery and paper output remain
**unverified until hardware is available**. The synthetic socket-sink and
coexistence CI proofs do **not** validate physical hardware. Before claiming
USB/network discovery, ink, firmware, media or color compatibility, follow
the [Ghostscript physical validation procedure](https://github.com/projectbluefin/ghostscript-printer-app/blob/main/docs/oci-physical-validation.md)
with this app's paths, UID 65532 and the assigned device node, and record
the printer model, serial, driver, options, restart result and observed
paper output.

The old `rockcraft.yaml` is retained for the upstream Rockcraft packaging
workflow, but Rockcraft no longer publishes this fork's FSDK OCI releases.

The following automatically updated list describes upstream Snap/Rockcraft
parts, not the source-pinned FSDK image above.

<!-- Begin Included Components -->
## Included Components
  - pappl v1.4.9
  - qpdf v11.10.1
  - ghostscript ghostpdl-10.05.1rc1_test002
  - cups v2.4.12
  - libcupsfilters 2.1.1
  - libppd 2.1.1
  - gutenprint debian/5.3.4.20220624T01008808d602-4
<!-- End Included Components -->

## COLOUR CALIBRATION

The image retains Gutenprint's calibration utility (`cups-calibrate`), the scan
target it opens (`/usr/share/cups/calibrate.ppm`) and the translated catalogues
its PPD generator reads at run time. See
[docs/calibration-payload.md](docs/calibration-payload.md) for the retention
contract, the hardware-free way CI verifies it on a real image, and the
localization that is intentionally not shipped.

## BUILDING WITHOUT PACKAGING OR INSTALLATION

You can also do a "quick-and-dirty" build without snapping and without
needing to install [PAPPL](https://www.msweet.org/pappl),
[cups-filters 2.x](https://github.com/OpenPrinting/cups-filters), and
[pappl-retrofit](https://github.com/OpenPrinting/pappl-retrofit) into
your system. You need a directory with the latest GIT snapshot of
PAPPL, the latest GIT snapshot of cups-filters, and the latest GIT
snapshot of pappl-retrofit (master branches of each). They all need to
be compiled (`./autogen.sh; ./configure; make`), installing not
needed. Also install the header files of all needed libraries
(installing "libcups2-dev" should do it).

In the directory with gutenprint-printer-app.c run the command line

```
gcc -o gutenprint-printer-app gutenprint-printer-app.c $PAPPL_SRC/pappl/libpappl.a $CUPS_FILTERS_SRC/.libs/libppd.a $CUPS_FILTERS_SRC/.libs/libcupsfilters.a $PAPPL_RETROFIT_SRC/.libs/libpappl-retrofit.a -ldl -lpthread  -lppd -lcups -lavahi-common -lavahi-client -lgnutls -ljpeg -lpng16 -ltiff -lz -lm -lusb-1.0 -lpam -lqpdf -lstdc++ -I. -I$PAPPL_SRC/pappl -I$CUPS_FILTERS_SRC/ppd -I$CUPS_FILTERS_SRC/cupsfilters -I$PAPPL_RETROFIT_SRC/pappl/retrofit -L$CUPS_FILTERS_SRC/.libs/ -L$PAPPL_RETROFIT_SRC/.libs/
```

There is also a Makefile, but this needs PAPPL, cups-filters 2.x, and
pappl-retrofit to be installed into your system.

Run

```
./gutenprint-printer-app --help
```

When running the non-snapped version, by default, PPD files are
searched for in

```
/usr/share/ppd/
/usr/lib/cups/driver/
/var/lib/gutenprint-printer-app/ppd/
```

You can set the `PPD_PATHS` environment variable to search other
places instead:

```
PPD_PATHS=/path/to/my/ppds:/my/second/place ./gutenprint-printer-app server
```

Simply put a colon-separated list of any amount of paths into the
variable. Creating a wrapper script is recommended.

Note that with a standard PAPPL installation only the simplified PPD
files of Gutenprint are considered, other PPD files are ignored. If
you want to use the expert PPDs of Gutenprint instead, you need to do
a simple modification on the PAPPL source code, setting
`PAPPL_MAX_VENDOR` in the pappl/printer.h to 256 instead of 32.

Printers are discovered via CUPS' backends plus Gutenprint's backend
for dye-sublimation printers using a proprietary USB communication
protocols. Printers are accepted if the model is explicitly supported,
but for some printers with common languages (especially PCL 4/5c/e)
there is also generic support.

USB Quirk rules in `/usr/share/cups/usb` and the `/etc/cups/snmp.conf`
file can get edited if needed.

Make sure you have Gutenprint and CUPS (at least its backends)
installed.

You also need Ghostscript to print PDF or PostScript jobs.

The test page is a file named `testpage.pdf`. Generate it from this
project's `testpage.ps` with Ghostscript, then set the TESTPAGE_DIR
environment variable to the directory that holds it:

```
gs -q -dSAFER -dBATCH -dNOPAUSE -dFIXEDMEDIA -sPAPERSIZE=letter -sDEVICE=pdfwrite -sOutputFile=testpage.pdf testpage.ps
TESTPAGE_DIR=`pwd` PPD_PATHS=/path/to/my/ppds:/my/second/place ./gutenprint-printer-app server
```

To print your own test page, name it `testpage.pdf` and set TESTPAGE_DIR
to the directory that holds it:

```
TESTPAGE_DIR=/path/to/my/testpage PPD_PATHS=/path/to/my/ppds:/my/second/place ./gutenprint-printer-app server
```

The test page shipped in the OCI image is the PDF that the application
actually prints, `testpage.pdf`, generated at image build time from this
project's own `testpage.ps`. What that file must be, where it must land and
how it is verified is recorded in [docs/testpage.md](docs/testpage.md).


## LEGAL STUFF

The Gutenprint Printer Application is Copyright © 2020 by Till Kamppeter.

It is derived from the HP PCL Printer Application, a first working model of
a raster Printer Application using PAPPL. It is available here:

https://github.com/michaelrsweet/hp-printer-app

The HP PCL Printer Application is Copyright © 2019-2020 by Michael R Sweet.

This software is licensed under the Apache License Version 2.0 with an exception
to allow linking against GPL2/LGPL2 software (like older versions of CUPS).  See
the files "LICENSE" and "NOTICE" for more information.

### OCI license evidence

The application source license is not a complete license inventory for the
composed printer image. See [OCI license evidence](docs/oci-licenses.md) for
source-notice review, SPDX inventory reporting, and image/index metadata checks.
