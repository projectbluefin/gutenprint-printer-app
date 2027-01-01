Run the device-selection regression against a freshly built application with
its Gutenprint PPD generator installed and `PAPPL_MAX_VENDOR >= 256`:

```sh
python3 tests/device-selection.py /path/to/gutenprint-printer-app
```

For an OCI image built from the current checkout, pass the container command
(`just verify` runs this against the image it builds):

```sh
python3 tests/device-selection.py -- podman run --rm \
  --entrypoint /usr/bin/gutenprint-printer-app ghcr.io/projectbluefin/gutenprint-printer-app:build
```

The test calls the real `drivers -o device-id=...` auto-add path. Unknown PCL
IDs must return no driver, while Epson Stylus Photo R300 and Canon PIXMA iP4000
must select their registered Gutenprint model drivers, including when their IDs
advertise PCL. It requires no hardware or generic PCL payload. It fails on an
empty inventory, missing models, explicitly simplified drivers, or application errors.
PAPPL-retrofit strips the Gutenprint suffix from display names; therefore this
test alone cannot prove expert PPD provenance. Run it on the expert-only build
and retain the expert-option validation from #9.

This verifies driver selection only. It does not replace the full OCI
print-to-socket-sink verification of filter output required by the issue, or
physical paper testing. The expert-option and OCI integration work is tracked
in #9 and #4 respectively.

`tests/coexistence.sh` runs two instances of the built image on one host
(ports `PORT` and `PORT+1`, default 18400/18401, sinks at `+1000`) with
separate volumes, gives each a different synthetic Gutenprint queue, prints
from both into separate socket sinks, and checks with `tests/mdns-browse.py`
that every `_ipp._tcp`/`_ipps._tcp` advertisement on the link belongs to
exactly one instance with that instance's port and `rp=` path, before and
after recreating both containers on their volumes. `tests/mdns-browse.py
<service type> [seconds]` is a dependency-free mDNS browser (multicast
PTR/SRV/TXT queries from port 5353, legacy unicast if the port cannot be
shared) that prints one JSON record for every port and TXT set each service
instance advertises, and one with a null port for an instance that never
resolves, so a conflicting or missing advertisement is never hidden. Its
decoders, queries and output are unit-tested in `tests/test_mdns_browse.py`
against hand-built packets, and its fallback to legacy unicast against a fake
socket. It needs host networking for the instances and
no Avahi client. Neither proves USB or paper output.

`tests/service-advertisements.sh` runs two instances of the built image on one
host (ports `PORT` and `PORT+1`, default 18546/18547) with separate state
volumes, discovers a real Gutenprint expert driver for the "Epson Stylus Photo
R1800" from each instance's live catalog, and adds an IPP queue for each pointing
at a socket sink. It then checks, before and after restarting one instance, that
the built image advertises no container-supplied `ssh._tcp`/`sftp-ssh._tcp`
records (the appliance serves neither) and that both IPP queues still resolve on
their distinct ports after startup and restart. `IMAGE`, `PORT` and `EVIDENCE_DIR`
override the image, ports and the evidence directory; `just verify-service-advertisements`
runs it. It does not prove physical USB or paper output.

`just validate` runs every `tests/test_*.py` unit suite on the host, with no
image and no network. `test_pick_vendor_option.py` drives
`tests/pick-vendor-option.py` with hand-built "Printing Defaults" HTML: it must
never return the CSRF `session` field or an IPP-mapped setting, it must report
the `selected` option as the default and some other value as the alternative,
and it must exit 1 when no flippable vendor `<select>` exists. The image build
only ever drives the picker with one real PPD's page, so these are the cases
`tests/device-settings-web-admin.sh` cannot reach.

Every image test that adds a printer (`socket-print.sh`, `appliance.sh`,
`coexistence.sh`, `service-advertisements.sh`, `vendor-options-payload.sh` and
`device-settings-web-admin.sh`) picks its driver with `tests/expert-driver.py`:
it reads the app's `drivers` listing on stdin and prints the name of the row
whose description is exactly the model followed by ` (en)`, or exits 1 with
the listing on stderr. `test_expert_driver.py` covers it with hand-built
listings; parse the listing there instead of inline in a new test.

`test_publish_stable_guard.py` runs the "Tag the verified image" script from
`.github/workflows/registry-actions.yml` in a throwaway git history, with
stand-ins for `skopeo` and `oras`. The script must refuse to move any tag when
the published commit does not descend from the one `:stable` carries, or when
`:stable` cannot be read, and must still allow the first publication. It must
set `:sha-<commit>` last, so an interrupted run can be run again.

`test_publish_registry_retry.py` runs the push and read-back helpers of the same
workflow with a stand-in for `skopeo`. They must try again only when the registry
does not know a fresh upload yet, give up after four attempts, and fail at once
on any other error.

`test_print_with_sink.py` runs the `print_with_sink` function of
`vendor-options-payload.sh` and `device-settings-web-admin.sh` with stand-ins
for the image and a socket sink that nothing connects to. Both must fail with
"no socket output captured" instead of waiting for the sink forever.

`tests/entrypoint-supervisor.sh` runs the launch and supervision tail of
`files/container-entrypoint.sh` on the host (`just validate` and
`just verify-entrypoint-validation` run it). It slices the real supervision,
daemon startup, PAPPL-argument and launch blocks out of the entrypoint by
marker, replaces `dbus-daemon`, `avahi-daemon` and `gutenprint-printer-app`
with stand-ins, and checks the forwarded PAPPL options (including the default
`server-port=18050`), the NOTICE that names the loopback-only web
administration, that any child exiting stops the others newest first and
propagates its status (a clean server exit still fails with 1), and that
SIGTERM and SIGINT stop every child once and exit 143. It also runs the
daemon startup block with the D-Bus socket and Avahi PID file of a killed
container left behind, and checks that both daemons still start. It also checks
that the block waits until Avahi answers on the system bus and fails when it
never does.
`tests/appliance.sh` covers only `podman stop` exiting 143 and a killed
`avahi-daemon` failing the container; the stop order, a clean server exit
failing with 1, SIGINT, the default port and the PAPPL option joining are
covered nowhere else.

`tests/appliance.sh` also proves that the administrative and log pages are
served to the host itself and to nothing else. It asks the running appliance
for `/logs` over the loopback address, which must answer `200`, and then asks
for `/logs`, `/logfile.txt`, `/config` and `/addprinter` from a non-loopback
address of the same host, which must answer `403`. Those requests are sent to
that network address, the way a client on the network reaches the appliance;
PAPPL answers `400` instead when a request claims `127.0.0.1` in `Host:` but
arrives from another address, so a request with that shape is checked
separately and must never be served. The non-loopback address is the one the
host would use for outbound traffic; on a host without one this admin-pages
check prints a `SKIP` line and returns, though `tests/appliance.sh` still fails
later at the listener check below. A PAPPL bump or a server option that opened
the admin pages to the network would fail the check.

`tests/appliance.sh` also verifies `PRINTER_APP_LISTEN_HOSTNAME=localhost`
against the built image (`tests/entrypoint-validation.sh` only checks that the
entrypoint forwards `-o listen-hostname=localhost`, not that PAPPL honours it).
First, as a control, it checks that the `PRINTER_APP_SERVER_OPTIONS=no-web-interface`
container without `PRINTER_APP_LISTEN_HOSTNAME` answers on the host's
non-loopback IPv4 address. It then starts a host-network container with
`PRINTER_APP_LISTEN_HOSTNAME=localhost`, waits for it to answer on `127.0.0.1`,
and requires that both HTTP and HTTPS requests to the host's non-loopback
address get no connection (`curl` status `000`). Unlike the admin-pages check,
a host without a non-loopback IPv4 address prints
`FAIL: no non-loopback IPv4 address to check the listener against` and exits 1
so the listener check cannot pass vacuously.
