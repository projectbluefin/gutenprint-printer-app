kind: junction
# fsdk-containers owns the one shared printing base (printing/base.bst): the
# patched FSDK CUPS, cups-filters, libcupsfilters, libppd, ghostscript,
# mutool, avahi-printing, PAPPL and pappl-retrofit. Reach FSDK only through
# fsdk-containers.bst:freedesktop-sdk.bst:... and add no patches, overrides
# or options here; see fsdk-containers docs/skills/printing-base.md.
sources:
- kind: git_repo
  url: github:projectbluefin/fsdk-containers.git
  track: main
  ref: 9f322fcdbfe3f27b45ebb2f62e921a2e4e113713

# The producer generates this gitignored include before invoking bst, and
# oci/printing-runtime-layer.bst lists it in variables: without expanding
# %{fsdk-version}. Stage a placeholder so BuildStream can load that element
# across the junction; the value is not part of the runtime layer's cache key.
- kind: local
  path: junction-files/fsdk-containers/include
  directory: include

config:
  options:
    arch: '%{arch}'
