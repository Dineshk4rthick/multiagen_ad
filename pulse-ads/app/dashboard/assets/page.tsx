import { FolderOpen, Upload, Image, Video, FileText, MoreHorizontal } from "lucide-react";

const assets = [
  { name: "hero-product.png", type: "Image", size: "2.4 MB", date: "2 days ago", icon: Image },
  { name: "summer-ad.mp4", type: "Video", size: "18.7 MB", date: "3 days ago", icon: Video },
  { name: "brand-guidelines.pdf", type: "Document", size: "5.1 MB", date: "1 week ago", icon: FileText },
  { name: "sneaker-collection.png", type: "Image", size: "3.8 MB", date: "1 week ago", icon: Image },
  { name: "promo-video.mp4", type: "Video", size: "24.2 MB", date: "2 weeks ago", icon: Video },
  { name: "logo-variations.png", type: "Image", size: "1.2 MB", date: "2 weeks ago", icon: Image },
];

export default function AssetsPage() {
  return (
    <div className="space-y-6">
      <div className="flex items-center justify-between">
        <div>
          <h2 className="text-2xl font-bold">Assets</h2>
          <p className="text-sm text-muted mt-1">
            Manage your brand assets, images, and media files
          </p>
        </div>
        <button className="inline-flex items-center gap-2 px-5 py-2.5 bg-primary text-background font-medium text-sm rounded-full hover:bg-primary-hover transition-default">
          <Upload className="w-4 h-4" />
          Upload Asset
        </button>
      </div>

      {/* Upload Area */}
      <div className="border-2 border-dashed border-surface-border rounded-2xl p-12 text-center hover:border-primary/30 transition-default cursor-pointer">
        <FolderOpen className="w-12 h-12 text-muted mx-auto mb-4" />
        <p className="text-muted">
          Drag & drop files here, or{" "}
          <span className="text-primary underline cursor-pointer">browse</span>
        </p>
        <p className="text-xs text-muted/50 mt-2">
          Supports PNG, JPG, MP4, PDF up to 50MB
        </p>
      </div>

      {/* Assets Grid */}
      <div className="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
        {assets.map((asset, i) => (
          <div
            key={i}
            className="bg-surface border border-surface-border rounded-2xl p-4 card-hover"
          >
            <div className="aspect-video bg-surface-light rounded-xl flex items-center justify-center mb-4">
              <asset.icon className="w-8 h-8 text-muted" />
            </div>
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm font-medium truncate">{asset.name}</p>
                <p className="text-xs text-muted mt-0.5">
                  {asset.type} • {asset.size} • {asset.date}
                </p>
              </div>
              <button className="w-7 h-7 bg-surface-light border border-surface-border rounded-lg flex items-center justify-center text-muted hover:text-foreground transition-default shrink-0 ml-2">
                <MoreHorizontal className="w-3.5 h-3.5" />
              </button>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
