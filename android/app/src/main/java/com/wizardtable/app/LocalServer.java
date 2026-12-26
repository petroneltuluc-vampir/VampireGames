package com.wizardtable.app;

import java.io.IOException;
import java.io.InputStream;
import java.net.Inet4Address;
import java.net.InetAddress;
import java.net.NetworkInterface;
import java.util.ArrayList;
import java.util.Collections;
import java.util.HashMap;
import java.util.HashSet;
import java.util.List;
import java.util.Map;
import java.util.Set;

import org.json.JSONArray;
import org.json.JSONObject;

import fi.iki.elonen.NanoHTTPD;
import fi.iki.elonen.NanoWSD;

/**
 * A small game server for playing without internet, for example over a phone's hotspot.
 *
 * It does two things:
 *  - serves the game page (index.html and its files) to every phone on the network, so the
 *    other players only need a browser;
 *  - relays messages between the players over a WebSocket at /ws, the same way the public
 *    relay does online: a player subscribes to topics and publishes messages to them, a
 *    message can be kept ("retained") for players who subscribe later, and a "last will"
 *    message is sent for a player whose connection drops.
 *
 * Messages are JSON text frames:
 *   from a player: {op:"sub", topics:[...]}, {op:"pub", topic, payload, retain},
 *                  {op:"will", topic, payload, retain}, {op:"bye"}
 *   to a player:   {op:"msg", topic, payload}
 */
public class LocalServer extends NanoWSD {

    /** Where the game's files come from (the app's assets on Android, a folder on a computer). */
    public interface Files {
        InputStream open(String path) throws IOException;
    }

    private final Files files;
    private final Map<String, Set<Player>> subscribers = new HashMap<>();
    private final Map<String, String> retained = new HashMap<>();

    public LocalServer(int port, Files files) {
        super(port);
        this.files = files;
    }

    /** Starts the server with no read timeout, so quiet players are not cut off. */
    public void begin() throws IOException {
        start(0, false);
    }

    // ---------- web pages ----------

    @Override
    protected Response serveHttp(IHTTPSession session) {
        String uri = session.getUri();
        if (uri == null || uri.equals("/") || uri.isEmpty()) uri = "/index.html";
        if (uri.contains("..")) return text(Response.Status.FORBIDDEN, "Not allowed");
        try {
            if (uri.equals("/local.js")) {
                JSONObject info = new JSONObject();
                info.put("app", isThisPhone(session.getRemoteIpAddress()));
                info.put("port", getListeningPort());
                info.put("addresses", addresses());
                return noCache(newFixedLengthResponse(Response.Status.OK, "application/javascript", "window.__WIZ_LOCAL=" + info + ";"));
            }
            if (uri.equals("/addresses.json")) {
                return noCache(newFixedLengthResponse(Response.Status.OK, "application/json", addresses().toString()));
            }
            InputStream in = files.open(uri.substring(1));
            return noCache(newChunkedResponse(Response.Status.OK, mime(uri), in));
        } catch (Exception e) {
            return text(Response.Status.NOT_FOUND, "Not found");
        }
    }

    private static Response text(Response.Status status, String body) {
        return newFixedLengthResponse(status, "text/plain; charset=utf-8", body);
    }

    private static Response noCache(Response r) {
        r.addHeader("Cache-Control", "no-store");
        return r;
    }

    private static String mime(String uri) {
        String u = uri.toLowerCase();
        if (u.endsWith(".html")) return "text/html; charset=utf-8";
        if (u.endsWith(".js")) return "application/javascript; charset=utf-8";
        if (u.endsWith(".json") || u.endsWith(".webmanifest")) return "application/json";
        if (u.endsWith(".png")) return "image/png";
        if (u.endsWith(".webp")) return "image/webp";
        if (u.endsWith(".svg")) return "image/svg+xml";
        if (u.endsWith(".css")) return "text/css; charset=utf-8";
        if (u.endsWith(".woff2")) return "font/woff2";
        return "application/octet-stream";
    }

    private static boolean isThisPhone(String ip) {
        return ip != null && (ip.equals("127.0.0.1") || ip.equals("::1") || ip.equals("0:0:0:0:0:0:0:1"));
    }

    /** This phone's addresses on local networks (its hotspot or Wi-Fi), e.g. 192.168.43.1. */
    public static JSONArray addresses() {
        JSONArray list = new JSONArray();
        try {
            for (NetworkInterface ni : Collections.list(NetworkInterface.getNetworkInterfaces())) {
                if (!ni.isUp() || ni.isLoopback()) continue;
                String name = ni.getName() == null ? "" : ni.getName();
                if (name.startsWith("rmnet") || name.startsWith("ccmni") || name.startsWith("tun") || name.startsWith("dummy")) continue;
                for (InetAddress a : Collections.list(ni.getInetAddresses())) {
                    if (!(a instanceof Inet4Address) || !a.isSiteLocalAddress()) continue;
                    JSONObject o = new JSONObject();
                    o.put("name", name);
                    o.put("ip", a.getHostAddress());
                    list.put(o);
                }
            }
        } catch (Exception ignored) {
        }
        return list;
    }

    // ---------- message relay ----------

    @Override
    protected WebSocket openWebSocket(IHTTPSession handshake) {
        return new Player(handshake);
    }

    synchronized void subscribe(Player p, String topic) {
        Set<Player> set = subscribers.get(topic);
        if (set == null) { set = new HashSet<>(); subscribers.put(topic, set); }
        set.add(p);
        p.topics.add(topic);
        String kept = retained.get(topic);
        if (kept != null) p.deliver(topic, kept);
    }

    synchronized void unsubscribeAll(Player p) {
        for (String t : p.topics) {
            Set<Player> set = subscribers.get(t);
            if (set != null) { set.remove(p); if (set.isEmpty()) subscribers.remove(t); }
        }
        p.topics.clear();
    }

    void publish(String topic, String payload, boolean retain) {
        List<Player> to;
        synchronized (this) {
            if (retain) {
                if (payload.isEmpty()) retained.remove(topic);
                else retained.put(topic, payload);
            }
            Set<Player> set = subscribers.get(topic);
            to = set == null ? new ArrayList<Player>() : new ArrayList<>(set);
        }
        for (Player p : to) p.deliver(topic, payload);
    }

    class Player extends WebSocket {
        final Set<String> topics = new HashSet<>();
        String willTopic, willPayload;
        boolean willRetain;

        Player(IHTTPSession handshake) {
            super(handshake);
        }

        void deliver(String topic, String payload) {
            try {
                JSONObject m = new JSONObject();
                m.put("op", "msg");
                m.put("topic", topic);
                m.put("payload", payload);
                send(m.toString());
            } catch (Exception ignored) {
            }
        }

        @Override
        protected void onOpen() {
        }

        @Override
        protected void onClose(WebSocketFrame.CloseCode code, String reason, boolean initiatedByRemote) {
            unsubscribeAll(this);
            String t = willTopic;
            willTopic = null;
            if (t != null) publish(t, willPayload == null ? "" : willPayload, willRetain);
        }

        @Override
        protected void onMessage(WebSocketFrame frame) {
            try {
                JSONObject m = new JSONObject(frame.getTextPayload());
                String op = m.optString("op");
                if (op.equals("sub")) {
                    JSONArray ts = m.optJSONArray("topics");
                    if (ts != null) for (int i = 0; i < ts.length(); i++) subscribe(this, ts.getString(i));
                } else if (op.equals("pub")) {
                    publish(m.getString("topic"), m.optString("payload", ""), m.optBoolean("retain", false));
                } else if (op.equals("will")) {
                    willTopic = m.getString("topic");
                    willPayload = m.optString("payload", "");
                    willRetain = m.optBoolean("retain", false);
                } else if (op.equals("bye")) {
                    willTopic = null; // left on purpose: no last will
                }
            } catch (Exception ignored) {
            }
        }

        @Override
        protected void onPong(WebSocketFrame pong) {
        }

        @Override
        protected void onException(IOException exception) {
        }
    }
}
