export default {
  fetch(request) {
    const destination = new URL(request.url);
    destination.protocol = "https:";
    destination.hostname = "sautx.com";
    destination.port = "";

    return Response.redirect(destination, 301);
  },
};
