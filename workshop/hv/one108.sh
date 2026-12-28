#!/bin/bash
n=$1; d=$2; shift 2; cd $d; timeout 200 node "$@" > /tmp/claude-0/-home-user/e392792f-a61d-5883-a532-8dc523d4cbba/scratchpad/hv/rest108/$n.log 2>&1; echo "$n exit $?"
