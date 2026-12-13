// Minimal public API declarations for arm64 cross-compilation without an SDK.
typedef _Bool BOOL;
typedef struct { double x, y, width, height; } CGRect;
@class NSURL, UIScene, UIWindowScene, UISceneSession, UISceneConnectionOptions;
@class UIApplication, NSDictionary, NSString;
__attribute__((objc_root_class))
@interface NSObject
+ (instancetype)alloc;
- (instancetype)init;
@end
@protocol UIApplicationDelegate
@end
@protocol UIWindowSceneDelegate
@end
@protocol WKNavigationDelegate
@end
@interface NSBundle : NSObject
+ (instancetype)mainBundle;
- (NSURL *)URLForResource:(NSString *)name withExtension:(NSString *)type;
@end
@interface UIView : NSObject
- (CGRect)bounds;
@end
@interface UIViewController : NSObject
@property(nonatomic,strong) UIView *view;
@end
@interface UIWindow : UIView
- (instancetype)initWithWindowScene:(UIWindowScene *)scene;
@property(nonatomic,strong) UIViewController *rootViewController;
- (void)makeKeyAndVisible;
@end
@interface WKWebViewConfiguration : NSObject
@property(nonatomic) unsigned long mediaTypesRequiringUserActionForPlayback;
@end
@interface WKWebView : UIView
- (instancetype)initWithFrame:(CGRect)frame configuration:(WKWebViewConfiguration *)config;
@property(nonatomic,weak) id<WKNavigationDelegate> navigationDelegate;
- (id)loadFileURL:(NSURL *)url allowingReadAccessToURL:(NSURL *)accessURL;
- (id)loadHTMLString:(NSString *)page baseURL:(id)url;
@end
extern int UIApplicationMain(int, char **, NSString *, NSString *);
