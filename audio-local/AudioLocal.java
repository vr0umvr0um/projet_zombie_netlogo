import org.nlogo.api.*;
import org.nlogo.core.Syntax;
import org.nlogo.core.SyntaxJ;
import java.io.File;
import java.net.URI;

// Petit pont local : NetLogo lance le lecteur audio fourni avec macOS.
public class AudioLocal extends DefaultClassManager {
  public void load(PrimitiveManager primitives) {
    primitives.addPrimitive("jouer", new Jouer());
    primitives.addPrimitive("etiquette", new Etiquette());
  }
  public static class Jouer implements Command {
    public Syntax getSyntax() {
      return SyntaxJ.commandSyntax(new int[] { Syntax.StringType() });
    }
    public void perform(Argument[] args, Context contexte) throws ExtensionException {
      try {
        String chemin = contexte.attachCurrentDirectory(args[0].getString());
        File fichier = chemin.startsWith("file:") ? new File(new URI(chemin)) : new File(chemin);
        if (!fichier.isFile()) throw new Exception("Fichier audio introuvable : " + fichier);
        if (!new File("/usr/bin/afplay").isFile()) throw new Exception("Ce lecteur local necessite macOS.");
        // Aucun shell ; le chemin reste un argument, et la simulation continue.
        new ProcessBuilder("/usr/bin/afplay", fichier.getAbsolutePath())
          .redirectOutput(ProcessBuilder.Redirect.DISCARD)
          .redirectError(ProcessBuilder.Redirect.INHERIT).start();
      } catch (Exception e) {
        throw new ExtensionException("Lecture audio : " + e.getMessage());
      }
    }
  }
  // Etiquette sur la couche de dessin, apres tous les objets : aucun nouvel agent.
  public static class Etiquette implements Command {
    public Syntax getSyntax() {
      return SyntaxJ.commandSyntax(new int[] { Syntax.StringType(), Syntax.NumberType(), Syntax.NumberType(), Syntax.NumberType() });
    }
    public void perform(Argument[] args, Context contexte) throws ExtensionException {
      try {
        String texte = args[0].getString();
        double taille = args[3].getDoubleValue();
        World monde = contexte.world();
        double marge = taille / Math.sqrt(2) + 0.05;
        double x = Math.max(monde.minPxcor() - 0.5 + marge, Math.min(monde.maxPxcor() + 0.5 - marge, args[1].getDoubleValue()));
        double y = Math.max(monde.minPycor() - 0.5 + marge, Math.min(monde.maxPycor() + 0.5 - marge, args[2].getDoubleValue()));
        java.awt.image.BufferedImage image = contexte.getDrawing();
        double echelle = image.getWidth() / (double) monde.worldWidth();
        double centreX = (x - monde.minPxcor() + 0.5) * echelle;
        double centreY = (monde.maxPycor() + 0.5 - y) * echelle;
        java.awt.Graphics2D g = image.createGraphics();
        try {
          g.setRenderingHint(java.awt.RenderingHints.KEY_TEXT_ANTIALIASING, java.awt.RenderingHints.VALUE_TEXT_ANTIALIAS_ON);
          g.setFont(new java.awt.Font("SansSerif", java.awt.Font.BOLD, Math.max(12, (int) Math.round(echelle * 0.67))));
          java.awt.FontMetrics f = g.getFontMetrics();
          int largeur = f.stringWidth(texte);
          int gauche = Math.max(3, Math.min(image.getWidth() - largeur - 3, (int) Math.round(centreX - largeur / 2.0)));
          int bas = (int) Math.round(centreY + taille * echelle * 0.43 + 3 + f.getAscent());
          if (bas + f.getDescent() > image.getHeight() - 3)
            bas = (int) Math.round(centreY - taille * echelle * 0.43 - 4);
          bas = Math.max(f.getAscent() + 3, Math.min(image.getHeight() - f.getDescent() - 3, bas));
          // Contour sombre discret pour lire meme si un objet passe derriere.
          g.setColor(java.awt.Color.BLACK);
          g.drawString(texte, gauche - 1, bas); g.drawString(texte, gauche + 1, bas);
          g.drawString(texte, gauche, bas - 1); g.drawString(texte, gauche, bas + 1);
          g.setColor(java.awt.Color.WHITE); g.drawString(texte, gauche, bas);
        } finally { g.dispose(); }
      } catch (Exception e) { throw new ExtensionException("Etiquette : " + e.getMessage()); }
    }
  }

}
