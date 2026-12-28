#!/bin/bash
# cycles of graphics programs on the Mali-G76: shc.sh a.vert a.frag [b.vert b.frag ...]
B=/tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/eco/mesa/build; LD_LIBRARY_PATH=$B/src/egl:$B/src/mapi/es2api:$B/src/mapi/shared-glapi:$B/src/gbm LIBGL_DRIVERS_PATH=$B/src/gallium/targets/dri GBM_BACKENDS_PATH=$B/src/gbm LD_PRELOAD=$B/src/panfrost/drm-shim/libpanfrost_noop_drm_shim.so PAN_GPU_ID=7211 BIFROST_MESA_DEBUG=shaderdb MESA_SHADER_CACHE_DISABLE=1 /tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/eco/mesa/tool/shc "$@" 2>&1
